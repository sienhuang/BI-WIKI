"""persist:把 ctx.files 逐页落库(含入库自动去重 + 建边 + 向量化)。

框架先行阶段保持这一步内聚(dedup + upsert + edges + index 同一循环),
与旧 pipeline.py 的写入循环逐行等价,确保零行为变化;后续再按需拆成独立 step。
"""

from __future__ import annotations

from uuid import UUID

from app.domain.models import Page, ReviewItem
from app.services.graph.links import extract_wikilinks
from app.services.ingest.context import IngestContext, WrittenPage
from app.services.ingest.steps.base import step
from app.services.ingest.steps.helpers import _find_duplicate, _index_page


@step("persist")
async def persist(ctx: IngestContext, cfg: dict) -> None:
    svc = ctx.svc
    project_id = ctx.project.id
    source = ctx.source
    dedup_high = cfg.get("high", ctx.dedup_high)
    dedup_mid = cfg.get("mid", ctx.dedup_mid)

    await ctx.emit(f"写入 {len(ctx.files)} 页…")
    can_dedup = ctx.can_dedup
    for f in ctx.files:
        fm = dict(f.frontmatter)
        # 确保 sources 字段含本次源文件名(可溯源)
        srcs = fm.get("sources")
        if not isinstance(srcs, list):
            srcs = []
        if source.filename not in srcs:
            srcs.append(source.filename)
        fm["sources"] = srcs

        # 保留手动置顶 weight_pin:re-ingest 用自动 weight 覆盖渲染,但用户手设的 pin 不该丢
        existing = await svc.repo.get_page(project_id, f.slug)
        if existing and existing.frontmatter.get("weight_pin") is not None:
            fm["weight_pin"] = existing.frontmatter["weight_pin"]
        # carry-forward 二次提炼回写的「相关洞察」:re-ingest 不丢,并把该段重新拼回正文(保持可检索)
        body = f.body
        if existing and existing.frontmatter.get("derived_insights"):
            from app.services.page_insights import apply_insights
            fm["derived_insights"] = existing.frontmatter["derived_insights"]
            body = apply_insights(f.body, fm["derived_insights"])
        # carry-forward NL2SQL 语义模型:同样 re-ingest 不丢、重渲染回正文
        if existing and existing.frontmatter.get("semantic_model"):
            from app.services.semantic_model import apply_semantic_model
            fm["semantic_model"] = existing.frontmatter["semantic_model"]
            body = apply_semantic_model(body, fm["semantic_model"])
        # carry-forward 指标语义模型(metric 页 re-ingest 不丢)
        if existing and existing.frontmatter.get("metric_model"):
            from app.services.metric_model import apply_metric_model
            fm["metric_model"] = existing.frontmatter["metric_model"]
            body = apply_metric_model(body, fm["metric_model"])

        page = Page(
            project_id=project_id,
            slug=f.slug,
            type=f.type,
            title=f.title,
            body=body,
            frontmatter=fm,
        )

        # ── M10-2 入库自动去重 ──
        if can_dedup:
            self_page = await svc.repo.get_page(project_id, f.slug)
            dup = await _find_duplicate(
                svc.vectors, svc.embedder, project_id, f, str(self_page.id) if self_page else None
            )
            if dup is not None and dup.raw_score >= dedup_high:
                matched = await svc.repo.get_page_by_id(project_id, UUID(dup.page_id))
                if matched is not None and matched.slug != f.slug:
                    # 高相似 → 自动合并进已有页:并 sources、必要时追加正文,不新建该 slug
                    msrc = sorted(set(matched.frontmatter.get("sources") or []) | set(srcs))
                    mfm = {**matched.frontmatter, "sources": msrc}
                    mbody = matched.body
                    if f.body.strip() and f.body.strip() not in matched.body:
                        mbody = (
                            matched.body.rstrip()
                            + f"\n\n<!-- 合并自来源 {source.filename} -->\n\n"
                            + f.body.strip()
                        )
                    merged = Page(
                        project_id=project_id, slug=matched.slug, type=matched.type,
                        title=matched.title, body=mbody, frontmatter=mfm,
                    )
                    saved = await svc.repo.upsert_page(merged, reason="merge")
                    await svc.repo.set_page_edges(project_id, saved.id, extract_wikilinks(saved.body))
                    try:
                        await _index_page(svc.vectors, svc.embedder, project_id, saved)
                    except Exception:  # noqa: BLE001
                        pass
                    ctx.merged_count += 1
                    await ctx.emit(f"自动合并:{f.slug} → {matched.slug}(相似 {dup.raw_score:.2f})")
                    continue
            elif dup is not None and dup.raw_score >= dedup_mid:
                matched = await svc.repo.get_page_by_id(project_id, UUID(dup.page_id))
                if matched is not None and matched.slug != f.slug:
                    # 中相似 → 照常建页,另发「疑似重复」审阅项
                    await svc.repo.create_review(
                        ReviewItem(
                            project_id=project_id, type="duplicate",
                            title=f"疑似重复:{f.slug} ↔ {matched.slug}",
                            description=f"向量相似度 {dup.raw_score:.2f},可能是同一主题的不同页,请人工确认。",
                            options=["Skip"], pages=[f.slug, matched.slug], source_id=source.id,
                        )
                    )

        saved = await svc.repo.upsert_page(page, reason="ingest")
        ctx.written.append(saved.slug)
        ctx.written_pages.append(WrittenPage(slug=saved.slug, type=saved.type, title=saved.title))

        # 建图:解析正文 [[wikilink]] 作为该页出边
        await svc.repo.set_page_edges(project_id, saved.id, extract_wikilinks(page.body))

        # 向量化(可选):配了 embedder + 向量库才做
        if svc.embedder is not None and svc.vectors is not None:
            try:
                await _index_page(svc.vectors, svc.embedder, project_id, saved)
            except Exception as e:  # noqa: BLE001 - 向量化失败不应让整个 ingest 失败
                await ctx.emit(f"向量化 {saved.slug} 失败(已跳过):{e}")
