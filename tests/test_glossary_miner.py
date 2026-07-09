"""自进化④ glossary miner:纯抽词/信号单测 + 门控集成测试。"""

from __future__ import annotations

from datetime import timedelta

from app.domain.models import Conversation, Message, Page, utcnow
from app.services.glossary.miner import (
    _extract_terms,
    _has_miss_signal,
    mine_glossary_candidates,
)
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import config_from_settings


# ── 纯函数单测(无 DB)──
def test_extract_terms_takes_whole_cjk_and_ascii():
    terms = _extract_terms("无尽对决 的 MLBB DAU 是多少")
    assert "无尽对决" in terms          # 整词,不是 bigram
    assert "MLBB" in terms and "DAU" in terms
    assert "无尽" not in terms          # 不应出现 bigram 碎片


def test_extract_terms_drops_stopwords():
    assert "查询" not in _extract_terms("查询 无尽对决")


def test_miss_signal_strong_when_no_refs():
    assert _has_miss_signal([], "随便什么答案", weak_score=0.3) is True


def test_miss_signal_strong_when_answer_says_unknown():
    refs = [{"slug": "a", "score": 0.9}]
    assert _has_miss_signal(refs, "知识库中没有相关信息", weak_score=0.3) is True


def test_miss_signal_weak_low_score():
    assert _has_miss_signal([{"slug": "a", "score": 0.1}], "有答案", weak_score=0.3) is True
    assert _has_miss_signal([{"slug": "a", "score": 0.8}], "有答案", weak_score=0.3) is False


# ── 门控集成测试(真实 SQLite repo)──
async def _seed_qa(repo, project_id, owner: str, question: str, base_ts):
    """种一条会话:user 提问 + assistant 空 refs 回答(=强缺映射信号)。"""
    conv = await repo.create_conversation(
        Conversation(project_id=project_id, owner_uid=owner)
    )
    await repo.add_message(Message(
        conversation_id=conv.id, role="user", content=question, created_at=base_ts,
    ))
    await repo.add_message(Message(
        conversation_id=conv.id, role="assistant", content="(没有找到相关内容)",
        references=[], created_at=base_ts + timedelta(seconds=1),
    ))


async def _fake_llm(config, messages):
    # 只结构化「无尽对决」,其余不给结构(测试仍应保留裸候选)
    return (
        '[{"term":"无尽对决","aliases":["决胜巅峰","ML"],'
        '"expansions":["ml_ods*","MLBB"],"note":"一款手游"}]'
    )


async def test_gating_min_freq_min_users_and_coverage(repo, project_id):
    now = utcnow()
    # 目标词:2 个用户各问一次 → freq=2 users=2 → 保留
    await _seed_qa(repo, project_id, "userA", "无尽对决 的日活", now)
    await _seed_qa(repo, project_id, "userB", "看下 无尽对决 留存", now)
    # 个人口癖:同一用户问两次 → freq=2 但 users=1 → 被 min_users 滤掉
    await _seed_qa(repo, project_id, "userC", "私有名词 怎么算", now)
    await _seed_qa(repo, project_id, "userC", "私有名词 的口径", now)
    # 已覆盖词:两个用户问 → freq/users 达标,但已有 glossary 页 → 去重滤掉
    await repo.upsert_page(Page(
        project_id=project_id, slug="gloss-jscd", type="glossary",
        title="决胜巅峰", body="别名:决胜巅峰",
    ))
    await _seed_qa(repo, project_id, "userA", "决胜巅峰 的收入", now)
    await _seed_qa(repo, project_id, "userB", "决胜巅峰 活跃", now)

    cands = await mine_glossary_candidates(
        repo=repo, llm_complete=_fake_llm, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id,
        lookback_days=7, min_freq=2, min_users=2, max_candidates=20, weak_score=0.3,
    )
    terms = {c.term for c in cands}
    assert "无尽对决" in terms
    assert "私有名词" not in terms      # min_users 门控
    assert "决胜巅峰" not in terms      # 已被 glossary 覆盖

    hit = next(c for c in cands if c.term == "无尽对决")
    assert hit.freq == 2 and hit.user_count == 2
    assert hit.expansions == ["ml_ods*", "MLBB"]   # LLM 结构化回填
    assert "决胜巅峰" in hit.aliases


async def test_llm_drops_terms_it_omits(repo, project_id):
    """LLM 成功时是「什么是业务词」的裁判:它没返回的词(口水词)应被丢弃。"""
    now = utcnow()
    await _seed_qa(repo, project_id, "userA", "无尽对决 的日活", now)
    await _seed_qa(repo, project_id, "userB", "无尽对决 留存", now)
    await _seed_qa(repo, project_id, "userA", "开玩笑呢 哈哈", now)
    await _seed_qa(repo, project_id, "userB", "开玩笑呢 好的", now)

    async def only_business(config, messages):
        return '[{"term":"无尽对决","aliases":["ML"],"expansions":["ml_ods*"],"note":"手游"}]'

    cands = await mine_glossary_candidates(
        repo=repo, llm_complete=only_business, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id,
        lookback_days=7, min_freq=2, min_users=2, max_candidates=20,
    )
    terms = {c.term for c in cands}
    assert terms == {"无尽对决"}          # 开玩笑呢 被 LLM 省略 → 丢弃


async def test_llm_exception_degrades_to_bare_candidates(repo, project_id):
    """LLM 调用异常时才降级:保留全部裸候选(无结构),交人工补。"""
    now = utcnow()
    await _seed_qa(repo, project_id, "userA", "无尽对决 的日活", now)
    await _seed_qa(repo, project_id, "userB", "无尽对决 留存", now)

    async def boom(config, messages):
        raise RuntimeError("LLM 端点不可达")

    cands = await mine_glossary_candidates(
        repo=repo, llm_complete=boom, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id,
        lookback_days=7, min_freq=2, min_users=2, max_candidates=20,
    )
    assert {c.term for c in cands} == {"无尽对决"}
    assert cands[0].aliases == [] and cands[0].expansions == []   # 裸候选,无结构


async def test_code_inventory_fed_into_llm_prompt(repo, project_id):
    """KB 的库前缀/代号清单应喂进 LLM 结构化 prompt,供其填 expansions。"""
    from app.domain.models import Page
    # 种几张 metric 页 → 代号 mlbb 应出现在 prompt 里
    for slug in ["metric.mlbb.a", "metric.mlbb.b", "metric.wegame.c"]:
        await repo.upsert_page(Page(project_id=project_id, slug=slug, type="metric", title=slug))
    now = utcnow()
    await _seed_qa(repo, project_id, "userA", "无尽对决 的日活", now)
    await _seed_qa(repo, project_id, "userB", "无尽对决 留存", now)

    seen_prompt = {}

    async def capture(config, messages):
        seen_prompt["user"] = messages[-1].content
        return '[{"term":"无尽对决","aliases":["MLBB"],"expansions":["mlbb"],"note":"手游"}]'

    cands = await mine_glossary_candidates(
        repo=repo, llm_complete=capture, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id,
        lookback_days=7, min_freq=2, min_users=2, max_candidates=20,
    )
    assert "mlbb" in seen_prompt["user"]          # 代号清单进了 prompt
    assert "wegame" in seen_prompt["user"]
    hit = next(c for c in cands if c.term == "无尽对决")
    assert hit.expansions == ["mlbb"]             # LLM 据清单填了库映射


async def test_lookback_excludes_old_qa(repo, project_id):
    old = utcnow() - timedelta(days=30)
    await _seed_qa(repo, project_id, "userA", "陈年老词 的日活", old)
    await _seed_qa(repo, project_id, "userB", "陈年老词 留存", old)
    cands = await mine_glossary_candidates(
        repo=repo, llm_complete=_fake_llm, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id,
        lookback_days=7, min_freq=2, min_users=2, max_candidates=20,
    )
    assert cands == []                 # 全在窗口外
