"""可观测:OpenTelemetry 追踪初始化。"""

from .tracing import instrument_db, setup_tracing, traced

__all__ = ["setup_tracing", "instrument_db", "traced"]
