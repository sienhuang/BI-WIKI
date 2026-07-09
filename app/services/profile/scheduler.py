"""定时用户画像提炼(自进化③ 阶段 C)。

进程内定时器,逐行仿 ScheduledGlossaryMiner。每 check_interval_s 醒一次,对每个项目,
若距上次自动提炼超过 interval_min,就对该项目下**每个活跃 owner_uid** 调一轮
refine_user_profile(cadence 门控在 refine 内部——新增对话轮数不足会自动跳过,故这里
即使天天扫也不会重复烧 LLM)。默认关;开了 profile_enabled + interval_min>0 才周期跑。
"""

from __future__ import annotations

import asyncio
import logging
import time

from app.domain.repository import WikiRepository
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.types import LLMConfig
from app.services.profile.profiler import LlmComplete, refine_user_profile

logger = logging.getLogger("biwiki.profile")


class ScheduledProfiler:
    def __init__(
        self,
        *,
        repo: WikiRepository,
        llm_complete: LlmComplete,
        llm_config: LLMConfig,
        prompts: PromptRegistry,
        interval_min: int,
        lookback_days: int,
        min_turns: int,
        min_support: int,
        max_terms: int,
        check_interval_s: int = 300,
    ):
        self._repo = repo
        self._llm_complete = llm_complete
        self._llm_config = llm_config
        self._prompts = prompts
        self._interval_min = interval_min
        self._lookback_days = lookback_days
        self._min_turns = min_turns
        self._min_support = min_support
        self._max_terms = max_terms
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
                logger.error("scheduled-profile tick 失败: %s", e)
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
            # 该项目下的活跃用户(有对话的 owner_uid;无主对话跳过——画像按人)
            uids = sorted({
                c.owner_uid for c in await self._repo.list_conversations(p.id) if c.owner_uid
            })
            if not uids:
                continue
            updated = 0
            for uid in uids:
                try:
                    r = await refine_user_profile(
                        repo=self._repo, llm_complete=self._llm_complete,
                        llm_config=self._llm_config, prompts=self._prompts,
                        project_id=p.id, owner_uid=uid,
                        lookback_days=self._lookback_days, min_turns=self._min_turns,
                        min_support=self._min_support, max_terms=self._max_terms,
                    )
                    if r is not None:
                        updated += 1
                except Exception as e:  # noqa: BLE001 - 单个用户失败不影响其余
                    logger.warning("scheduled-profile: 项目 %s uid %s 提炼失败: %s", p.name, uid, e)
            logger.info(
                "scheduled-profile: 项目 %s 提炼 %d/%d 个用户画像", p.name, updated, len(uids)
            )
