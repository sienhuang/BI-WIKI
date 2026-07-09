"""自进化① 阶段 C:ScheduledEvalFeedback 定时器单测。

只测调度语义(关闭 / 新 done 运行才产 / 游标去重 / 无 done 运行 noop),
不重测归类本身(见 test_eval_feedback.py)。直接调 tick() 而非跑 _loop,避免真实 sleep。
"""

from __future__ import annotations

from app.domain.models import ReviewStatus
from app.services.eval.feedback_scheduler import ScheduledEvalFeedback
from app.services.eval.models import EvalItem, EvalResult, EvalRun
from app.services.eval.store import EvalStore


async def _seed_miss_run(store: EvalStore, project_id) -> EvalRun:
    """一个 done 运行,含一道召回未命中的题(有金标)→ 必产 missing-page。"""
    run = EvalRun(project_id=project_id, status="done", item_count=1)
    await store.create_run(run)
    item = await store.create_item(EvalItem(
        project_id=project_id, question="退款政策是什么", expected_slugs=["faq.refund"]))
    await store.add_result(EvalResult(
        run_id=run.id, item_id=item.id, question="退款政策是什么", recall_hit=False, refs=[]))
    return run


def _make(store, repo, *, interval_min: int) -> ScheduledEvalFeedback:
    return ScheduledEvalFeedback(
        repo=repo, store=store, interval_min=interval_min, check_interval_s=300,
    )


async def _open_count(repo, project_id) -> int:
    reviews = await repo.list_reviews(project_id, ReviewStatus.open)
    return sum(1 for r in reviews if r.type in ("missing-page", "enrich-page"))


async def test_tick_noop_when_disabled(session_factory, repo, project_id):
    store = EvalStore(session_factory)
    await _seed_miss_run(store, project_id)
    await _make(store, repo, interval_min=0).tick()      # interval<=0 → 关闭
    assert await _open_count(repo, project_id) == 0


async def test_tick_consumes_latest_done_run(session_factory, repo, project_id):
    store = EvalStore(session_factory)
    await _seed_miss_run(store, project_id)
    await _make(store, repo, interval_min=60).tick()
    assert await _open_count(repo, project_id) >= 1


async def test_tick_cursor_skips_already_consumed_run(session_factory, repo, project_id):
    store = EvalStore(session_factory)
    await _seed_miss_run(store, project_id)
    sched = _make(store, repo, interval_min=60)
    await sched.tick()
    first = await _open_count(repo, project_id)
    await sched.tick()                                   # 同一 run + 游标 → 不重复消费
    assert await _open_count(repo, project_id) == first


async def test_tick_noop_without_done_run(session_factory, repo, project_id):
    store = EvalStore(session_factory)
    run = EvalRun(project_id=project_id, status="running")   # 未完成 → 不消费
    await store.create_run(run)
    await _make(store, repo, interval_min=60).tick()
    assert await _open_count(repo, project_id) == 0
