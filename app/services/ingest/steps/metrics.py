"""chart-json 路的步骤:render_metrics —— 把 chart-index 指标定义确定性渲染成指标页。

与 render_tables 同构:零幻觉、无 LLM,按 (scope, key) 聚合,一指标一页。
"""

from __future__ import annotations

from app.services.ingest.context import IngestContext
from app.services.ingest.metric_render import render_metric_pages
from app.services.ingest.steps.base import step


@step("render_metrics")
async def render_metrics(ctx: IngestContext, cfg: dict) -> None:
    await ctx.emit("检测到 chart-index:确定性渲染指标页(每指标一页)…")
    ctx.files = render_metric_pages(ctx.text or "", ctx.source.filename)
    await ctx.emit(f"解析出 {len(ctx.files)} 个指标")
