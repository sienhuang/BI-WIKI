"""document 路的步骤:analyze(分析)→ generate(生成)→ parse(解析 FILE/REVIEW 块)。"""

from __future__ import annotations

from app.domain.repository import PageFilter
from app.services.ingest.context import IngestContext
from app.services.ingest.parser import parse_file_blocks, parse_review_blocks
from app.services.ingest.steps.base import step
from app.services.llm.types import ChatMessage, Role


def _doc_text(ctx: IngestContext) -> str:
    """非结构化文档:超长截断(与今天等价的确定性截断)。"""
    text = ctx.text or ""
    if len(text) > ctx.max_source_chars:
        text = text[: ctx.max_source_chars] + "\n\n[... 源文档过长,已截断 ...]"
    return text


@step("analyze")
async def analyze(ctx: IngestContext, cfg: dict) -> None:
    text = _doc_text(ctx)
    # 现有页(给分析做判重背景)
    existing = await ctx.svc.repo.list_pages(ctx.project.id, PageFilter(limit=200))
    existing_titles = [f"{p.type}: {p.title}" for p in existing]
    await ctx.emit("Step 1/2:分析源文档…")
    sys_prompt = await ctx.render_prompt(
        "analysis", {"purpose": ctx.project.purpose_md, "existing_titles": existing_titles}
    )
    user_prompt = await ctx.render_prompt(
        "analysis_user", {"source_filename": ctx.source.filename, "text": text}
    )
    analysis = await ctx.svc.llm_complete(
        ctx.svc.llm_config,
        [
            ChatMessage(role=Role.system, content=sys_prompt),
            ChatMessage(role=Role.user, content=user_prompt),
        ],
    )
    ctx.analysis = analysis
    ctx.add_metric("analysis_chars", len(analysis))
    ctx.add_metric("llm_chars", len(analysis))


@step("generate")
async def generate(ctx: IngestContext, cfg: dict) -> None:
    text = _doc_text(ctx)
    await ctx.emit("Step 2/2:生成 wiki 页…")
    sys_prompt = await ctx.render_prompt(
        "generation",
        {
            "schema": ctx.project.schema_md,
            "purpose": ctx.project.purpose_md,
            "source_filename": ctx.source.filename,
        },
    )
    user_prompt = await ctx.render_prompt(
        "generation_user", {"analysis": ctx.analysis, "text": text}
    )
    generation = await ctx.svc.llm_complete(
        ctx.svc.llm_config,
        [
            ChatMessage(role=Role.system, content=sys_prompt),
            ChatMessage(role=Role.user, content=user_prompt),
        ],
    )
    ctx.generation = generation
    ctx.add_metric("llm_chars", len(generation))


@step("parse")
async def parse(ctx: IngestContext, cfg: dict) -> None:
    ctx.files = parse_file_blocks(ctx.generation)
    ctx.reviews = parse_review_blocks(ctx.generation)
