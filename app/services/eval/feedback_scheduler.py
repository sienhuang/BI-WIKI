"""自进化① 阶段 C:定时消费 eval 结果,自动产靶向 review。

进程内定时器,仿 ScheduledGlossaryMiner。每 check_interval_s 醒一次,对每个项目:
取最近一次 done 运行,若还没被消费过(last_run 游标)就调 propose_reviews——
把该轮的缺页/弱答/弱类失败信号变成「建页」/「富化」review。**只建 review、不直接改 KB**
(人工审批是护栏,与手动路由同一条 propose_reviews)。

默认关(手动 POST /feedback 触发为主);开了 eval_feedback_enabled + interval_min>0 才周期跑。
游标去重:同一运行只消费一次,没有新评测就不重复产(propose_reviews 内部还有一层 review 去重兜底)。
"""

from __future__ import annotations

import asyncio
import logging
import time

from app.domain.repository import WikiRepository
from app.services.eval.feedback import propose_reviews
from app.services.eval.store import EvalStore

logger = logging.getLogger("biwiki.eval")


class ScheduledEvalFeedback:
    def __init__(
        self,
        *,
        repo: WikiRepository,
        store: EvalStore,
        interval_min: int,
        weak_score: float = 60.0,
        weak_folder_score: float = 60.0,
        min_runs: int = 2,
        max_reviews: int = 20,
        check_interval_s: int = 300,
    ):
        self._repo = repo
        self._store = store
        self._interval_min = interval_min
        self._weak_score = weak_score
        self._weak_folder_score = weak_folder_score
        self._min_runs = min_runs
        self._max_reviews = max_reviews
        self._check_interval_s = check_interval_s
        self._last: dict[str, float] = {}       # project_id -> 上次消费的单调时间(节流)
        self._processed: dict[str, str] = {}     # project_id -> 已消费的最近 run_id(游标去重)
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
                logger.error("scheduled-eval-feedback tick 失败: %s", e)
            await asyncio.sleep(self._check_interval_s)

    async def _latest_done_run(self, project_id):
        for r in await self._store.list_runs(project_id, limit=10):
            if r.status == "done":
                return r
        return None

    async def tick(self) -> None:
        if self._interval_min <= 0:
            return
        now = time.monotonic()
        for p in await self._repo.list_projects():
            pid = str(p.id)
            last = self._last.get(pid, 0.0)
            if last and (now - last) < self._interval_min * 60:
                continue
            latest = await self._latest_done_run(p.id)
            if latest is None or self._processed.get(pid) == str(latest.id):
                continue   # 无 done 运行 / 该运行已消费过 → 没新评测,不重复产
            self._last[pid] = now
            created = await propose_reviews(
                repo=self._repo,
                store=self._store,
                project_id=p.id,
                run_id=latest.id,
                weak_score=self._weak_score,
                weak_folder_score=self._weak_folder_score,
                min_runs=self._min_runs,
                max_reviews=self._max_reviews,
            )
            self._processed[pid] = str(latest.id)   # 成功后再落游标(失败下轮重试)
            logger.info(
                "scheduled-eval-feedback: 项目 %s 运行 %s 产 %d 条靶向 review",
                p.name, latest.id, created,
            )
