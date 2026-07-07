"""定时二次提炼:每隔 interval 自动对各项目跑一轮治理扫描。

进程内定时器,仿 ScheduledEvaluator。每 check_interval_s 醒一次,对每个有页的项目,
若距上次自动提炼超过 refine_interval_min 就触发一轮(mode=governance)。
默认关(手动/API 触发为主);开了才周期跑。
"""

from __future__ import annotations

import asyncio
import logging
import time

from app.services.refine.runner import RefineJobRunner

logger = logging.getLogger("biwiki.refine")


class ScheduledRefiner:
    def __init__(
        self,
        *,
        runner: RefineJobRunner,
        repo,
        interval_min: int,
        check_interval_s: int = 300,
    ):
        self._runner = runner
        self._repo = repo
        self._interval_min = interval_min
        self._check_interval_s = check_interval_s
        self._last: dict[str, float] = {}   # project_id -> 上次自动提炼的单调时间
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
                logger.error("scheduled-refine tick 失败: %s", e)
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
            self._last[pid] = now
            await self._runner.schedule(p.id, mode="governance")
            logger.info("scheduled-refine: 触发项目 %s 的治理扫描", p.name)
