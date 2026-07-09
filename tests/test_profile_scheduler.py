"""自进化③ 阶段 C:ScheduledProfiler 定时器单测。

只测调度语义(关闭 / 到点触发 / 节流),不重测提炼本身(见 test_profile_profiler.py)。
直接调 tick() 而非跑 _loop,避免真实 sleep。
"""

from __future__ import annotations

from datetime import timedelta

from app.domain.models import Conversation, Message, utcnow
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import config_from_settings
from app.services.profile.scheduler import ScheduledProfiler


async def _seed_turn(repo, project_id, owner: str, question: str, ts):
    conv = await repo.create_conversation(Conversation(project_id=project_id, owner_uid=owner))
    await repo.add_message(Message(
        conversation_id=conv.id, role="user", content=question, created_at=ts,
    ))
    await repo.add_message(Message(
        conversation_id=conv.id, role="assistant", content="(略)",
        created_at=ts + timedelta(seconds=1),
    ))


async def _fake_llm(config, messages):
    return '{"role":"数据分析师","domains":["留存"],"terms":[],"style":"简洁"}'


def _make_profiler(repo, *, interval_min: int) -> ScheduledProfiler:
    return ScheduledProfiler(
        repo=repo, llm_complete=_fake_llm, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), interval_min=interval_min,
        lookback_days=3650, min_turns=2, min_support=2, max_terms=20,
    )


async def test_tick_noop_when_interval_disabled(repo, project_id):
    now = utcnow()
    await _seed_turn(repo, project_id, "userA", "留存 q0", now)
    await _seed_turn(repo, project_id, "userA", "留存 q1", now + timedelta(minutes=1))

    await _make_profiler(repo, interval_min=0).tick()      # interval<=0 → 关闭,不提炼
    assert await repo.get_user_profile(project_id, "userA") is None


async def test_tick_profiles_active_users_when_due(repo, project_id):
    now = utcnow()
    await _seed_turn(repo, project_id, "userA", "留存 q0", now)
    await _seed_turn(repo, project_id, "userA", "留存 q1", now + timedelta(minutes=1))

    await _make_profiler(repo, interval_min=60).tick()     # 首次 → 触发
    p = await repo.get_user_profile(project_id, "userA")
    assert p is not None and p.version == 1


async def test_tick_throttles_within_interval(repo, project_id):
    now = utcnow()
    await _seed_turn(repo, project_id, "userA", "留存 q0", now)
    await _seed_turn(repo, project_id, "userA", "留存 q1", now + timedelta(minutes=1))

    prof = _make_profiler(repo, interval_min=60)
    await prof.tick()
    assert (await repo.get_user_profile(project_id, "userA")).version == 1

    # 新增够格的新对话(越过 cursor),但立即再 tick → 项目级节流跳过,不该再提炼
    await _seed_turn(repo, project_id, "userA", "留存 later0", now + timedelta(hours=1))
    await _seed_turn(repo, project_id, "userA", "留存 later1", now + timedelta(hours=1, minutes=1))
    await prof.tick()
    assert (await repo.get_user_profile(project_id, "userA")).version == 1   # 未到间隔 → 版本不动


async def test_tick_skips_projects_without_active_users(repo, project_id):
    # 无任何对话 → 无活跃用户 → 不建画像,也不报错
    await _make_profiler(repo, interval_min=60).tick()
    assert await repo.get_user_profile(project_id, "userA") is None
