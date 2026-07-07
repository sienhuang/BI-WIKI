"""轻量分步计时:把一次请求里各步骤耗时(毫秒)记下来,最后打一行日志。

仅服务端日志,不改任何 API 契约。用法:

    t = StepTimer()
    with t.step("keyword"):
        ...
    t.mark("ttft", ms)          # 无法用 with 包的(如流式首 token)手动记
    t.log("search q=...", hits=3)
    # → INFO  biwiki.timing  ⏱ search q=... | keyword=12.3ms vector=45.1ms total=70.2ms hits=3
"""

from __future__ import annotations

import logging
from contextlib import contextmanager
from time import perf_counter

logger = logging.getLogger("biwiki.timing")


class StepTimer:
    def __init__(self) -> None:
        self._t0 = perf_counter()
        self.timings: dict[str, float] = {}

    @contextmanager
    def step(self, name: str):
        t = perf_counter()
        try:
            yield
        finally:
            self.timings[name] = round((perf_counter() - t) * 1000, 1)

    async def timed(self, name: str, awaitable):
        """计时单个 await 调用并返回其结果——只需把 `await X` 改成 `await t.timed("n", X)`。"""
        t = perf_counter()
        try:
            return await awaitable
        finally:
            self.timings[name] = round((perf_counter() - t) * 1000, 1)

    def mark(self, name: str, ms: float) -> None:
        """手动记一个步骤耗时(毫秒),用于无法用 with 包裹的场景。"""
        self.timings[name] = round(ms, 1)

    def total_ms(self) -> float:
        return round((perf_counter() - self._t0) * 1000, 1)

    def log(self, label: str, **extra: object) -> None:
        steps = " ".join(f"{k}={v}ms" for k, v in self.timings.items())
        ex = "".join(f" {k}={v}" for k, v in extra.items())
        logger.info("⏱ %s | %s total=%sms%s", label, steps, self.total_ms(), ex)
