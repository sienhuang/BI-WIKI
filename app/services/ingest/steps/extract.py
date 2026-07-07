"""extract:provider 取字节后抽取纯文本(写 ctx.raw_bytes / ctx.text)。"""

from __future__ import annotations

from app.services.ingest.context import IngestContext
from app.services.ingest.steps.base import step
from app.services.preprocess import extract_text


@step("extract")
async def extract(ctx: IngestContext, cfg: dict) -> None:
    # 取原文(完整,不截断;截断只在 document 路的 LLM 摘要步骤里做)。
    data = await ctx.svc.store.get(ctx.source.object_key)
    ctx.raw_bytes = data
    ctx.text = extract_text(ctx.source.filename, data)
