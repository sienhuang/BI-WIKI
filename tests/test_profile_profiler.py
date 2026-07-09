"""自进化③ 用户画像提炼:纯函数单测 + cadence/稳定性/locked/幂等集成测试。"""

from __future__ import annotations

from datetime import timedelta

from app.domain.models import Conversation, Message, UserProfile, utcnow
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import config_from_settings
from app.services.profile.profiler import (
    _norm_domains,
    _norm_terms,
    _parse_profile,
    _promote_domains,
    _promote_terms,
    refine_user_profile,
)


# ── 纯函数单测(无 DB)──
def test_parse_profile_tolerates_fences():
    data = _parse_profile('```json\n{"role":"分析师","domains":["留存"]}\n```')
    assert data == {"role": "分析师", "domains": ["留存"]}


def test_parse_profile_returns_none_on_garbage():
    assert _parse_profile("not json") is None
    assert _parse_profile("") is None


def test_norm_domains_dedup_preserves_order():
    assert _norm_domains(["留存", "留存", " 付费 "]) == ["留存", "付费"]


def test_norm_terms_accepts_dict_and_str():
    out = _norm_terms([{"term": "大盘", "meaning": "全量DAU"}, "留存率", {"bad": 1}])
    assert out == [{"term": "大盘", "meaning": "全量DAU"}, {"term": "留存率", "meaning": ""}]


def test_promote_domains_first_seen_goes_tentative():
    active, tent = _promote_domains([], [], ["留存", "付费"])
    assert active == [] and tent == ["留存", "付费"]      # 首现 → 全落候选


def test_promote_domains_recurrence_promotes():
    active, tent = _promote_domains([], ["留存"], ["留存", "付费"])
    assert active == ["留存"]        # 上轮候选、本轮复现 → 转正
    assert tent == ["付费"]          # 新出现 → 候选


def test_promote_domains_drops_stale_tentative():
    # 上轮候选「留存」本轮没再出现 → 丢弃(一次性护栏)
    active, tent = _promote_domains([], ["留存"], ["付费"])
    assert active == [] and tent == ["付费"]


def test_promote_terms_recurrence_promotes():
    active, tent = _promote_terms([], [{"term": "大盘", "meaning": ""}],
                                  [{"term": "大盘", "meaning": "全量DAU"}])
    assert [t["term"] for t in active] == ["大盘"]
    assert tent == []


# ── 集成测试(真实 SQLite repo)──
async def _seed_turn(repo, pid, uid, question, ts, answer="好的"):
    conv = await repo.create_conversation(Conversation(project_id=pid, owner_uid=uid))
    await repo.add_message(Message(
        conversation_id=conv.id, role="user", content=question, created_at=ts,
    ))
    await repo.add_message(Message(
        conversation_id=conv.id, role="assistant", content=answer,
        created_at=ts + timedelta(seconds=1),
    ))


def _fake_llm(payload: str):
    async def _llm(config, messages):
        return payload
    return _llm


async def test_cadence_gate_skips_when_too_few_turns(repo, project_id):
    now = utcnow()
    await _seed_turn(repo, project_id, "userA", "无尽对决 留存怎么样", now)
    result = await refine_user_profile(
        repo=repo, llm_complete=_fake_llm('{"role":"分析师","domains":["留存"]}'),
        llm_config=config_from_settings(), prompts=PromptRegistry(repo),
        project_id=project_id, owner_uid="userA",
        lookback_days=30, min_turns=3, min_support=2, max_terms=20,
    )
    assert result is None                                    # 1 轮 < min_turns=3
    assert await repo.get_user_profile(project_id, "userA") is None


async def test_first_refine_domains_go_tentative_role_set(repo, project_id):
    now = utcnow()
    for i in range(3):
        await _seed_turn(repo, project_id, "userA", f"付费和留存 问题{i}", now + timedelta(minutes=i))
    llm = _fake_llm(
        '{"role":"数据分析师","domains":["留存","付费"],'
        '"terms":[{"term":"大盘","meaning":"全量DAU"}],"style":"先结论后SQL"}'
    )
    p = await refine_user_profile(
        repo=repo, llm_complete=llm, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id, owner_uid="userA",
        lookback_days=30, min_turns=2, min_support=2, max_terms=20,
    )
    assert p is not None
    assert p.role == "数据分析师" and p.style == "先结论后SQL"   # 综述项立即生效
    assert p.domains == [] and p.terms == []                    # 首现 → 尚未转正
    assert p.tentative["domains"] == ["留存", "付费"]            # 落候选,等复现
    assert [t["term"] for t in p.tentative["terms"]] == ["大盘"]
    assert p.version == 1


async def test_second_refine_promotes_recurring_signals(repo, project_id):
    now = utcnow()
    llm = _fake_llm(
        '{"role":"分析师","domains":["留存"],"terms":[{"term":"大盘","meaning":"全量DAU"}]}'
    )
    # 第一轮
    for i in range(2):
        await _seed_turn(repo, project_id, "userA", f"留存 q{i}", now + timedelta(minutes=i))
    await refine_user_profile(
        repo=repo, llm_complete=llm, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id, owner_uid="userA",
        lookback_days=30, min_turns=2, min_support=2, max_terms=20,
    )
    # 第二轮:更晚的新问答(越过 source_cursor),同样信号复现 → 转正
    for i in range(2):
        await _seed_turn(repo, project_id, "userA", f"留存 later{i}", now + timedelta(hours=1, minutes=i))
    p = await refine_user_profile(
        repo=repo, llm_complete=llm, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id, owner_uid="userA",
        lookback_days=30, min_turns=2, min_support=2, max_terms=20,
    )
    assert p is not None and p.version == 2
    assert p.domains == ["留存"]                       # 复现 → 转正 active
    assert [t["term"] for t in p.terms] == ["大盘"]
    assert p.tentative["domains"] == []


async def test_idempotent_second_call_without_new_turns(repo, project_id):
    now = utcnow()
    for i in range(2):
        await _seed_turn(repo, project_id, "userA", f"留存 q{i}", now + timedelta(minutes=i))
    llm = _fake_llm('{"role":"分析师","domains":["留存"]}')
    args = dict(
        repo=repo, llm_complete=llm, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id, owner_uid="userA",
        lookback_days=30, min_turns=2, min_support=2, max_terms=20,
    )
    first = await refine_user_profile(**args)
    assert first is not None and first.version == 1
    second = await refine_user_profile(**args)              # 无新增轮 → 跳过
    assert second is None
    assert (await repo.get_user_profile(project_id, "userA")).version == 1


async def test_locked_field_not_overwritten(repo, project_id):
    now = utcnow()
    await repo.upsert_user_profile(UserProfile(
        project_id=project_id, owner_uid="userA", role="资深DBA",
        locked_fields=["role"], version=1,
    ))
    for i in range(2):
        await _seed_turn(repo, project_id, "userA", f"付费 q{i}", now + timedelta(minutes=i))
    p = await refine_user_profile(
        repo=repo, llm_complete=_fake_llm('{"role":"新手","domains":["付费"]}'),
        llm_config=config_from_settings(), prompts=PromptRegistry(repo),
        project_id=project_id, owner_uid="userA",
        lookback_days=30, min_turns=2, min_support=2, max_terms=20,
    )
    assert p is not None and p.role == "资深DBA"           # locked → 自动提炼不覆盖


async def test_llm_failure_preserves_existing(repo, project_id):
    now = utcnow()
    await repo.upsert_user_profile(UserProfile(
        project_id=project_id, owner_uid="userA", role="分析师",
        domains=["留存"], version=5,
    ))
    for i in range(2):
        await _seed_turn(repo, project_id, "userA", f"q{i}", now + timedelta(minutes=i))

    async def boom(config, messages):
        raise RuntimeError("LLM 不可达")

    p = await refine_user_profile(
        repo=repo, llm_complete=boom, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id, owner_uid="userA",
        lookback_days=30, min_turns=2, min_support=2, max_terms=20,
    )
    assert p is None                                       # 失败 → 不更新
    kept = await repo.get_user_profile(project_id, "userA")
    assert kept.version == 5 and kept.role == "分析师"      # 旧画像原样保留
