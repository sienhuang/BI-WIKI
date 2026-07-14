"""OpenTelemetry 追踪初始化(仿 setup_logging 的风格,幂等 + 开关门控)。

- setup_tracing(app):设 TracerProvider + 导出器,自动插桩 FastAPI(请求)与 httpx(出站 LLM/embedding HTTP)。
  在 create_app 里调(app 启动前),否则 add_middleware 会因应用已启动而报错。
- instrument_db(engine):自动插桩 SQLAlchemy(需 engine,在 lifespan 里调)。

全部受 settings.otel_enabled 门控:关 → 直接 return,不引入任何开销;
LLM 客户端里的 span 即使不初始化也安全(默认 no-op provider → 非记录 span)。
"""

from __future__ import annotations

import asyncio
import logging
from functools import wraps

from opentelemetry import trace

from app.config import get_settings

logger = logging.getLogger("biwiki.otel")

_provider_ready = False


def traced(name: str | None = None, tracer: str = "biwiki"):
    """装饰器:把一个函数(同步/异步都行)包进一个 span,免去到处写 `with start_as_current_span`。

    - span 名默认取函数名,可显式传 name。
    - otel 未开时是**廉价 no-op**(proxy tracer 出非记录 span)。
    - 需要补属性时,函数体内 `from opentelemetry import trace; trace.get_current_span().set_attribute(...)`。

    用法:
        @traced()                      # span 名 = 函数名
        async def ground_tables(...): ...

        @traced("agent.suggest_sql")   # 自定义 span 名
        async def suggest_sql(...): ...
    """
    def deco(fn):
        span_name = name or fn.__name__
        tr = trace.get_tracer(tracer)   # proxy:真正的 provider 在 span 创建时才解析(晚于本装饰)
        if asyncio.iscoroutinefunction(fn):
            @wraps(fn)
            async def awrap(*args, **kwargs):
                with tr.start_as_current_span(span_name):
                    return await fn(*args, **kwargs)
            return awrap

        @wraps(fn)
        def wrap(*args, **kwargs):
            with tr.start_as_current_span(span_name):
                return fn(*args, **kwargs)
        return wrap
    return deco


def _ensure_provider(s) -> None:
    """设一次全局 TracerProvider + 导出器(有 endpoint 走 OTLP,否则控制台)。"""
    global _provider_ready
    if _provider_ready:
        return
    from opentelemetry import trace
    from opentelemetry.sdk.resources import Resource
    from opentelemetry.sdk.trace import TracerProvider
    from opentelemetry.sdk.trace.export import BatchSpanProcessor, ConsoleSpanExporter

    provider = TracerProvider(resource=Resource.create({"service.name": s.otel_service_name}))
    if s.otel_exporter_endpoint:
        from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter

        exporter = OTLPSpanExporter(endpoint=s.otel_exporter_endpoint, insecure=True)
    else:
        exporter = ConsoleSpanExporter()   # dev:trace 直接打印到 stderr
    provider.add_span_processor(BatchSpanProcessor(exporter))
    trace.set_tracer_provider(provider)
    _provider_ready = True


def setup_tracing(app) -> None:
    """create_app 里调:初始化 provider + 插桩 FastAPI/httpx。otel 关则 no-op。"""
    s = get_settings()
    if not s.otel_enabled:
        return
    _ensure_provider(s)
    from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
    from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor

    FastAPIInstrumentor.instrument_app(app)   # 每个 HTTP 请求一棵 trace
    HTTPXClientInstrumentor().instrument()    # 出站 LLM/embedding HTTP(自研 provider 也走 httpx)
    # 日志-追踪关联由 setup_logging 的 _TraceIdFilter 负责(直接从当前 span 取 trace_id 注入日志)。
    logger.info(
        "otel tracing 已启用 (service=%s, exporter=%s)",
        s.otel_service_name, s.otel_exporter_endpoint or "console",
    )


def instrument_db(engine) -> None:
    """lifespan 里调(engine 已建):插桩 SQLAlchemy。otel 关则 no-op。"""
    s = get_settings()
    if not s.otel_enabled:
        return
    from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor

    try:
        # async engine 的底层同步 engine 才是插桩目标
        SQLAlchemyInstrumentor().instrument(engine=engine.sync_engine)
    except Exception as e:  # noqa: BLE001 - 插桩失败不应阻断启动
        logger.warning("otel sqlalchemy 插桩失败: %s", e)
