"""Step 抽象 + 全局注册表 + 带错误策略的执行器。

每个 Step 单一职责、按名注册;步骤间只通过 IngestContext 通信(靠 recipe 顺序保证依赖)。
`cfg` 是 recipe 里这一步的局部配置(dedup 阈值、用哪个 prompt key、enable flag…)。
"""

from __future__ import annotations

import logging
from typing import Awaitable, Callable, Literal, Protocol

from app.services.ingest.context import IngestContext

log = logging.getLogger("biwiki.ingest")

Criticality = Literal["critical", "optional"]

# 一个 step 既可以是实现了协议的对象,也可以是个裸协程函数(见 register_fn)。
StepFn = Callable[[IngestContext, dict], Awaitable[None]]


class Step(Protocol):
    name: str
    criticality: Criticality

    async def run(self, ctx: IngestContext, cfg: dict) -> None: ...   # 读写 ctx,无返回


STEP_REGISTRY: dict[str, Step] = {}


def register_step(step: Step) -> None:
    STEP_REGISTRY[step.name] = step


class _FnStep:
    """把一个协程函数包成 Step(省去为每步写一个类)。"""

    def __init__(self, name: str, fn: StepFn, criticality: Criticality) -> None:
        self.name = name
        self._fn = fn
        self.criticality = criticality

    async def run(self, ctx: IngestContext, cfg: dict) -> None:
        await self._fn(ctx, cfg)


def step(name: str, *, criticality: Criticality = "critical") -> Callable[[StepFn], StepFn]:
    """装饰器:把协程函数注册为名为 `name` 的 step,并原样返回该函数。"""

    def deco(fn: StepFn) -> StepFn:
        register_step(_FnStep(name, fn, criticality))
        return fn

    return deco


def get_step(name: str) -> Step:
    try:
        return STEP_REGISTRY[name]
    except KeyError:
        raise KeyError(f"未注册的 ingest step: {name!r}(已注册:{sorted(STEP_REGISTRY)})")


async def run_step_guarded(s: Step, ctx: IngestContext, cfg: dict) -> None:
    """按 criticality 执行:critical 失败即抛(job error);optional 失败记日志+进度后继续。

    把今天散落在 ingest_source 里的 try/except 框架化。
    """
    try:
        await s.run(ctx, cfg)
    except Exception as e:  # noqa: BLE001 - 错误策略由 criticality 决定
        if getattr(s, "criticality", "critical") == "optional":
            log.warning("ingest step %s 失败(optional,已跳过):%s", s.name, e)
            await ctx.emit(f"{s.name} 失败(已跳过):{e}")
            return
        raise
