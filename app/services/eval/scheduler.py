"""定时评估:每隔 interval 自动跑一次评测集,沉淀分数曲线。

进程内定时器,仿 ScheduledImporter。每 check_interval_s 醒一次,对每个有评测题的项目,
若距上次自动评测超过 eval_interval_min 就触发一轮(trigger=scheduled)。
"""

from __future__ import annotations

import asyncio
import logging
import time

from app.services.eval.runner import EvalRunner
from app.services.eval.store import EvalStore

logger = logging.getLogger("biwiki.eval")


class ScheduledEvaluator:
    def __init__(
        self,
        *,
        store: EvalStore,
        runner: EvalRunner,
        repo,
        interval_min: int,
        check_interval_s: int = 300,
    ):
        self._store = store
        self._runner = runner
        self._repo = repo
        self._interval_min = interval_min
        self._check_interval_s = check_interval_s
        self._last: dict[str, float] = {}  # project_id -> 上次自动评测的单调时间
        self._task: asyncio.Task | None = None

    async def start(self) -> None:
        self._task = asyncio.create_task(self._loop())

    async def stop(self) -> None:
        if self._task is not None:
            self._task.cancel()
            self._task = None

    async def _loop(self) -> None:
        while True:
            try:
                await self.tick()
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001 - 后台任务,单次失败不退出循环
                logger.error("scheduled-eval tick 失败: %s", e)
            await asyncio.sleep(self._check_interval_s)

    async def tick(self) -> None:
        if self._interval_min <= 0:
            return
        now = time.monotonic()
        for p in await self._repo.list_projects():
            pid = str(p.id)
            last = self._last.get(pid, 0.0)
            if last and (now - last) < self._interval_min * 60:
                continue
            if not self._runner.has_capacity():
                continue
            items = await self._store.list_items(p.id, only_enabled=True)
            if not items:
                continue
            self._last[pid] = now
            await self._runner.schedule(p.id, trigger="scheduled", note="定时自动评测")
            logger.info("scheduled-eval: 触发项目 %s 的评测(%d 题)", p.name, len(items))
