"""table-json 路的步骤:render_tables(确定性渲染)/ enrich(LLM 富化)/ knowledge(跨表知识)。"""

from __future__ import annotations

from app.services.ingest.context import IngestContext
from app.services.ingest.steps.base import step
from app.services.ingest.steps.helpers import _enrich_table_pages, _extract_table_knowledge
from app.services.ingest.table_render import render_table_pages
from app.services.lineage.table_lineage import load_table_lineage_index


@step("render_tables")
async def render_tables(ctx: IngestContext, cfg: dict) -> None:
    # 结构化表 JSON → 确定性渲染(无损、无截断、每表一页),不走生成式摘要。
    await ctx.emit("检测到表元数据 JSON:确定性渲染(每表一页)…")
    lineage = await load_table_lineage_index()  # 连不上/未配置 → 空索引,降级为占位
    if lineage:
        await ctx.emit("已加载表级血缘,补充上下游…")
    ctx.files = render_table_pages(ctx.text or "", ctx.source.filename, lineage=lineage)


@step("enrich", criticality="optional")
async def enrich(ctx: IngestContext, cfg: dict) -> None:
    # cfg.enabled 缺省时回退到运行时旗标 ctx.enrich_tables(保持现行为)。
    if not cfg.get("enabled", ctx.enrich_tables) or not ctx.files:
        return
    await ctx.emit(f"AI 富化 {len(ctx.files)} 张表的业务语义…")
    sys_prompt = await ctx.render_prompt("table_enrich", {"purpose": ctx.project.purpose_md})
    # 取 user 模板原文(保留 {body} 占位,由 helper 在循环里逐表填充)
    user_tmpl = await ctx.render_prompt("table_enrich_user", {})
    ctx.files, enrich_chars = await _enrich_table_pages(
        ctx.svc.llm_complete, ctx.svc.llm_config, sys_prompt, user_tmpl, ctx.files, ctx.progress
    )
    ctx.add_metric("llm_chars", enrich_chars)


@step("knowledge", criticality="optional")
async def knowledge(ctx: IngestContext, cfg: dict) -> None:
    if not cfg.get("enabled", ctx.extract_knowledge) or not ctx.files:
        return
    # 除了表实体,再从一批表里识别跨表的 concept/finding/methodology/synthesis。
    await ctx.emit("从表识别概念/发现等知识页…")
    sys_prompt = await ctx.render_prompt(
        "table_knowledge",
        {
            "purpose": ctx.project.purpose_md,
            "schema": ctx.project.schema_md,
            "source_filename": ctx.source.filename,
        },
    )
    # 取 user 模板原文(保留 {digest} 占位,由 helper 填充)
    user_tmpl = await ctx.render_prompt("table_knowledge_user", {})
    extra_files, extra_reviews, k_chars = await _extract_table_knowledge(
        ctx.svc.llm_complete, ctx.svc.llm_config, sys_prompt, user_tmpl, ctx.files, ctx.progress
    )
    if extra_files:
        await ctx.emit(f"识别出 {len(extra_files)} 个知识页")
    ctx.files = ctx.files + extra_files
    ctx.reviews = ctx.reviews + extra_reviews
    ctx.add_metric("llm_chars", k_chars)
