"""自进化④ 阶段 B:ScheduledGlossaryMiner 定时器单测。

只测调度语义(关闭 / 到点触发 / 节流),不重测挖掘本身(见 test_glossary_miner.py)。
直接调 tick() 而非跑 _loop,避免真实 sleep。
"""

from __future__ import annotations

from datetime import timedelta

from app.domain.models import Conversation, Message, Project, ReviewStatus, utcnow
from app.services.glossary.scheduler import ScheduledGlossaryMiner
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import config_from_settings


async def _seed_qa(repo, project_id, owner: str, question: str, base_ts):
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
    return '[{"term":"无尽对决","aliases":["ML"],"expansions":["mlbb"],"note":"手游"}]'


def _make_miner(repo, *, interval_min: int) -> ScheduledGlossaryMiner:
    return ScheduledGlossaryMiner(
        repo=repo, llm_complete=_fake_llm, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), interval_min=interval_min,
        lookback_days=7, min_freq=2, min_users=2, max_candidates=20,
    )


async def _open_glossary_reviews(repo, project_id) -> int:
    reviews = await repo.list_reviews(project_id, status=ReviewStatus.open)
    return sum(1 for r in reviews if r.type == "glossary-term")


async def test_tick_noop_when_interval_disabled(repo, project_id):
    now = utcnow()
    await _seed_qa(repo, project_id, "userA", "无尽对决 的日活", now)
    await _seed_qa(repo, project_id, "userB", "无尽对决 留存", now)

    await _make_miner(repo, interval_min=0).tick()   # interval<=0 → 关闭,不挖
    assert await _open_glossary_reviews(repo, project_id) == 0


async def test_tick_creates_reviews_when_due(repo, project_id):
    now = utcnow()
    await _seed_qa(repo, project_id, "userA", "无尽对决 的日活", now)
    await _seed_qa(repo, project_id, "userB", "无尽对决 留存", now)

    await _make_miner(repo, interval_min=60).tick()  # 首次 → 触发
    assert await _open_glossary_reviews(repo, project_id) >= 1


async def test_tick_throttles_within_interval(repo, project_id):
    now = utcnow()
    await _seed_qa(repo, project_id, "userA", "无尽对决 的日活", now)
    await _seed_qa(repo, project_id, "userB", "无尽对决 留存", now)

    miner = _make_miner(repo, interval_min=60)
    await miner.tick()
    first = await _open_glossary_reviews(repo, project_id)
    await miner.tick()                                # 立即再 tick,未到间隔 → 跳过
    assert await _open_glossary_reviews(repo, project_id) == first


async def test_per_project_false_is_skipped_others_participate(repo, project_id):
    """全局总闸开(调度器已跑)下,glossary_mining=False 的项目被跳过,None/True 参与。"""
    now = utcnow()
    # 默认 fixture 项目:glossary_mining=None → 参与
    await _seed_qa(repo, project_id, "userA", "无尽对决 的日活", now)
    await _seed_qa(repo, project_id, "userB", "无尽对决 留存", now)
    # 被排除的项目:glossary_mining=False → 即使有够格问答也不挖
    off = await repo.create_project(Project(name="off-proj", glossary_mining=False))
    await _seed_qa(repo, off.id, "userA", "无尽对决 的日活", now)
    await _seed_qa(repo, off.id, "userB", "无尽对决 留存", now)

    await _make_miner(repo, interval_min=60).tick()

    assert await _open_glossary_reviews(repo, project_id) >= 1   # None → 参与
    assert await _open_glossary_reviews(repo, off.id) == 0       # False → 跳过
