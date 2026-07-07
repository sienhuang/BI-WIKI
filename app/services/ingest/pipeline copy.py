"""两步 ingest 编排:source → 分析 → 生成 → 解析 → 落库。

LLM 调用通过 llm_complete 参数注入(默认走真实 client.complete),
便于测试用 mock 跑通整条管线而不烧 token。
"""

from __future__ import annotations

from typing import Awaitable, Callable
from uuid import UUID

from pydantic import BaseModel

from app.domain.models import Page, ReviewItem
from app.domain.repository import PageFilter, WikiRepository
from app.infra.storage.base import ObjectStore
from app.infra.vectors.base import ChunkVector, VectorStore
from app.services.chunk import chunk_markdown
from app.services.embedding import EmbeddingProvider
from app.services.graph.links import extract_wikilinks
from app.services.ingest.parser import parse_file_blocks, parse_review_blocks
from app.services.ingest.prompts import build_analysis_prompt, build_generation_prompt
from app.services.llm.client import complete as default_complete
from app.services.llm.types import ChatMessage, LLMConfig, Role
from app.services.preprocess import extract_text


async def _index_page(
    vectors: VectorStore, embedder: EmbeddingProvider, project_id: UUID, page: Page
) -> None:
    """把一页分块、embedding、写入向量库(覆盖式)。"""
    chunks = chunk_markdown(page.body)
    if not chunks:
        return
    # 每块带上标题与所属 heading,提升可检索性
    texts = [f"{page.title}\n{c.heading}\n{c.text}".strip() for c in chunks]
    vecs = await embedder.embed(texts)
    cvs = [
        ChunkVector(chunk_index=c.index, heading=c.heading, text=c.text, vector=v)
        for c, v in zip(chunks, vecs)
    ]
    await vectors.upsert_chunks(str(project_id), str(page.id), cvs)

# (config, messages) -> 完整文本
LlmComplete = Callable[[LLMConfig, list[ChatMessage]], Awaitable[str]]
# 进度回调:接收一句人类可读的状态文本
ProgressCb = Callable[[str], Awaitable[None]]


async def _emit(cb: ProgressCb | None, msg: str) -> None:
    if cb is not None:
        await cb(msg)


class WrittenPage(BaseModel):
    slug: str
    type: str   # entity|concept|source|query|...
    title: str


class IngestResult(BaseModel):
    source_id: UUID
    source_filename: str  # 源文件名,前端直接展示(免去用 source_id 反查)
    written_slugs: list[str]            # 仅 slug(向后兼容)
    written_pages: list[WrittenPage]    # 带类型/标题的完整页面信息
    page_count: int
    review_count: int
    merged_count: int = 0               # 自动合并掉的重复页数(M10-2)
    analysis_chars: int
    llm_chars: int = 0                  # 本次 LLM 用量近似(分析+生成字符数,M10-4 计量)


async def _find_duplicate(vectors, embedder, project_id, f, self_id):
    """对一个待写入页做向量判重,返回最相似的「其他页」命中(VectorHit)或 None。"""
    text = f"{f.title}\n{f.body}".strip()
    if not text:
        return None
    vec = (await embedder.embed([text]))[0]
    hits = await vectors.search(str(project_id), vec, top_k=5)
    for h in hits:
        if h.page_id == self_id:
            continue
        return h  # hits 已按相似度降序,第一个「不同页」即最相似
    return None


async def ingest_source(
    *,
    repo: WikiRepository,
    store: ObjectStore,
    llm_config: LLMConfig,
    project_id: UUID,
    source_id: UUID,
    llm_complete: LlmComplete = default_complete,
    max_source_chars: int = 60_000,
    on_progress: ProgressCb | None = None,
    embedder: EmbeddingProvider | None = None,
    vectors: VectorStore | None = None,
    dedup: bool = True,
    dedup_high: float = 0.92,
    dedup_mid: float = 0.82,
) -> IngestResult:
    project = await repo.get_project(project_id)
    if project is None:
        raise ValueError("project not found")
    source = await repo.get_source(project_id, source_id)
    if source is None:
        raise ValueError("source not found")

    # 1) 取原文。超长则截断,避免超出 LLM 上下文(完整长文档分块分析留待后续里程碑)。todo, 防止超过上下文
    data = await store.get(source.object_key)
    text = extract_text(source.filename, data)
    if len(text) > max_source_chars:
        text = text[:max_source_chars] + "\n\n[... 源文档过长,已截断 ...]"

    # 现有页(给分析做判重背景;M6 会换成向量 top-K)
    existing = await repo.list_pages(project_id, PageFilter(limit=200))
    existing_titles = [f"{p.type}: {p.title}" for p in existing]

    # 2) Step1 分析
    await _emit(on_progress, "Step 1/2:分析源文档…")
    analysis = await llm_complete(
        llm_config,
        [
            ChatMessage(role=Role.system, content=build_analysis_prompt(project.purpose_md, existing_titles)),
            ChatMessage(role=Role.user, content=f"分析以下源文档(文件:{source.filename}):\n\n{text}"),
        ],
    )

    # 3) Step2 生成
    await _emit(on_progress, "Step 2/2:生成 wiki 页…")
    generation = await llm_complete(
        llm_config,
        [
            ChatMessage(
                role=Role.system,
                content=build_generation_prompt(project.schema_md, project.purpose_md, source.filename),
            ),
            ChatMessage(
                role=Role.user,
                content=f"## 分析(仅作上下文,勿复述)\n{analysis}\n\n## 原文\n{text}\n\n现在只输出 FILE/REVIEW 块。",
            ),
        ],
    )

    # 4) 解析 + 落库
    files = parse_file_blocks(generation)
    reviews = parse_review_blocks(generation)
    await _emit(on_progress, f"写入 {len(files)} 页…")

    can_dedup = dedup and embedder is not None and vectors is not None
    written: list[str] = []
    written_pages: list[WrittenPage] = []
    merged_count = 0
    for f in files:
        fm = dict(f.frontmatter)
        # 确保 sources 字段含本次源文件名(可溯源)
        srcs = fm.get("sources")
        if not isinstance(srcs, list):
            srcs = []
        if source.filename not in srcs:
            srcs.append(source.filename)
        fm["sources"] = srcs

        page = Page(
            project_id=project_id,
            slug=f.slug,
            type=f.type,
            title=f.title,
            body=f.body,
            frontmatter=fm,
        )

        # ── M10-2 入库自动去重 ── todo 这个要重点关注，如何让信息更好的进行确定是语意相近的。
        if can_dedup:
            self_page = await repo.get_page(project_id, f.slug)
            dup = await _find_duplicate(
                vectors, embedder, project_id, f, str(self_page.id) if self_page else None
            )
            if dup is not None and dup.score >= dedup_high:
                matched = await repo.get_page_by_id(project_id, UUID(dup.page_id))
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
                    saved = await repo.upsert_page(merged, reason="merge")
                    await repo.set_page_edges(project_id, saved.id, extract_wikilinks(saved.body))
                    try:
                        await _index_page(vectors, embedder, project_id, saved)
                    except Exception:  # noqa: BLE001
                        pass
                    merged_count += 1
                    await _emit(on_progress, f"自动合并:{f.slug} → {matched.slug}(相似 {dup.score:.2f})")
                    continue
            elif dup is not None and dup.score >= dedup_mid:
                matched = await repo.get_page_by_id(project_id, UUID(dup.page_id))
                if matched is not None and matched.slug != f.slug:
                    # 中相似 → 照常建页,另发「疑似重复」审阅项
                    await repo.create_review(
                        ReviewItem(
                            project_id=project_id, type="duplicate",
                            title=f"疑似重复:{f.slug} ↔ {matched.slug}",
                            description=f"向量相似度 {dup.score:.2f},可能是同一主题的不同页,请人工确认。",
                            options=["Skip"], pages=[f.slug, matched.slug], source_id=source_id,
                        )
                    )

        saved = await repo.upsert_page(page, reason="ingest")
        written.append(saved.slug)
        written_pages.append(WrittenPage(slug=saved.slug, type=saved.type, title=saved.title))

        # 建图:解析正文 [[wikilink]] 作为该页出边
        await repo.set_page_edges(project_id, saved.id, extract_wikilinks(page.body))

        # 向量化(可选):配了 embedder + 向量库才做
        if embedder is not None and vectors is not None:
            try:
                await _index_page(vectors, embedder, project_id, saved)
            except Exception as e:  # noqa: BLE001 - 向量化失败不应让整个 ingest 失败
                await _emit(on_progress, f"向量化 {saved.slug} 失败(已跳过):{e}")

    # 5) 落库审阅项(矛盾/缺页/建议)
    for rv in reviews:
        await repo.create_review(
            ReviewItem(
                project_id=project_id,
                type=rv.type,
                title=rv.title,
                description=rv.description,
                options=rv.options,
                search_queries=rv.search,
                pages=rv.pages,
                source_id=source_id,
            )
        )

    return IngestResult(
        source_id=source_id,
        source_filename=source.filename,
        written_slugs=written,
        written_pages=written_pages,
        page_count=len(written),
        review_count=len(reviews),
        merged_count=merged_count,
        analysis_chars=len(analysis),
        llm_chars=len(analysis) + len(generation),
    )
