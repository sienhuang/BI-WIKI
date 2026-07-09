"""定时 glossary 挖掘:每隔 interval 自动对各项目扫最近问答挖高频未覆盖业务词。

进程内定时器,逐行仿 ScheduledRefiner。每 check_interval_s 醒一次,对每个项目,
若距上次自动挖掘超过 interval_min 就调一轮 propose_and_review(只建 review、不建页——
人工审批是护栏)。默认关(手动/API 触发为主);开了 glossary_mining_enabled + interval_min>0 才周期跑。
"""

from __future__ import annotations

import asyncio
import logging
import time

from app.domain.repository import WikiRepository
from app.services.glossary.miner import LlmComplete, propose_and_review
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.types import LLMConfig

logger = logging.getLogger("biwiki.glossary")


class ScheduledGlossaryMiner:
    def __init__(
        self,
        *,
        repo: WikiRepository,
        llm_complete: LlmComplete,
        llm_config: LLMConfig,
        prompts: PromptRegistry,
        interval_min: int,
        lookback_days: int,
        min_freq: int,
        min_users: int,
        max_candidates: int,
        weak_score: float = 0.3,
        check_interval_s: int = 300,
    ):
        self._repo = repo
        self._llm_complete = llm_complete
        self._llm_config = llm_config
        self._prompts = prompts
        self._interval_min = interval_min
        self._lookback_days = lookback_days
        self._min_freq = min_freq
        self._min_users = min_users
        self._max_candidates = max_candidates
        self._weak_score = weak_score
        self._check_interval_s = check_interval_s
        self._last: dict[str, float] = {}   # project_id -> 上次自动挖掘的单调时间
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
                logger.error("scheduled-glossary tick 失败: %s", e)
            await asyncio.sleep(self._check_interval_s)

    async def tick(self) -> None:
        if self._interval_min <= 0:
            return
        now = time.monotonic()
        for p in await self._repo.list_projects():
            # 全局 ENABLED 是总闸(main.py 决定是否启动本循环);这里按项目细粒度排除:
            # glossary_mining=False 的项目跳过,None/True 参与。
            if p.glossary_mining is False:
                continue
            pid = str(p.id)
            last = self._last.get(pid, 0.0)
            if last and (now - last) < self._interval_min * 60:
                continue
            self._last[pid] = now
            created = await propose_and_review(
                repo=self._repo,
                llm_complete=self._llm_complete,
                llm_config=self._llm_config,
                prompts=self._prompts,
                project_id=p.id,
                lookback_days=self._lookback_days,
                min_freq=self._min_freq,
                min_users=self._min_users,
                max_candidates=self._max_candidates,
                weak_score=self._weak_score,
            )
            logger.info("scheduled-glossary: 项目 %s 挖掘出 %d 条词条候选", p.name, created)
