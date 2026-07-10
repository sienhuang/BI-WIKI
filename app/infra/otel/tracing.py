"""OpenTelemetry 追踪初始化(仿 setup_logging 的风格,幂等 + 开关门控)。

- setup_tracing(app):设 TracerProvider + 导出器,自动插桩 FastAPI(请求)与 httpx(出站 LLM/embedding HTTP)。
  在 create_app 里调(app 启动前),否则 add_middleware 会因应用已启动而报错。
- instrument_db(engine):自动插桩 SQLAlchemy(需 engine,在 lifespan 里调)。

全部受 settings.otel_enabled 门控:关 → 直接 return,不引入任何开销;
LLM 客户端里的 span 即使不初始化也安全(默认 no-op provider → 非记录 span)。
"""

from __future__ import annotations

import logging

from app.config import get_settings

logger = logging.getLogger("biwiki.otel")

_provider_ready = False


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
