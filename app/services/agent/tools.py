"""BI 分析 agent 的接地工具(M0):把已有能力包成"取地面事实"的函数。

M0 是固定链路(非 tool-use 循环),这里就是普通 async 函数;M2 上循环时再给它们套 JSON schema
当 tool 暴露给模型。设计见 docs/bi-agent-design.md §2/§4。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Awaitable, Callable
from uuid import UUID

from app.domain.repository import WikiRepository
from app.infra.otel import traced
from app.infra.vectors.base import VectorStore
from app.services.embedding import EmbeddingProvider
from app.services.llm.types import ChatMessage, LLMConfig
from app.services.search.hybrid import hybrid_search
from app.services.search.rewrite import rewrite_query
from app.services.semantic_model import render_semantic_model_section

LlmComplete = Callable[[LLMConfig, list[ChatMessage]], Awaitable[str]]


@dataclass
class GroundedTable:
    """一张可用于 NL2SQL 的表:标识 + 白名单列 + 喂 LLM 的可读语义。"""

    slug: str                              # 表标识(entity 页 slug,通常 <db>.<table>)
    title: str
    columns: list[str] = field(default_factory=list)  # 列白名单(来自 semantic_model.columns[].name)
    semantic_md: str = ""                  # render_semantic_model_section 渲染的语义(接地上下文)
    score: float = 0.0
    has_semantics: bool = False            # 是否有 semantic_model(无则只能给 body 摘要,列白名单空)


@traced()
async def resolve_terms(
    *,
    llm_complete: LlmComplete,
    llm_config: LLMConfig,
    repo: WikiRepository,
    vectors: VectorStore,
    embedder: EmbeddingProvider,
    project_id: UUID,
    query: str,
) -> tuple[str, list[str]]:
    """业务名 → 库表关键词:强制走 glossary 改写(force=True,不看全局开关)。

    返回 (改写后查询, 用到的 glossary slug)。无词表命中/失败则原样返回。
    """
    return await rewrite_query(
        llm_complete=llm_complete, llm_config=llm_config,
        repo=repo, vectors=vectors, embedder=embedder,
        project_id=project_id, query=query, force=True,
    )


@traced()
async def ground_tables(
    *,
    repo: WikiRepository,
    vectors: VectorStore,
    embedder: EmbeddingProvider,
    project_id: UUID,
    search_query: str,
    exact_query: str,
    limit: int,
) -> list[GroundedTable]:
    """检索相关 entity 页 → 组装成 GroundedTable(带 semantic_model 的优先)。

    M0 只接 entity(SQL 的 FROM 对象);metric 页留待 M0+/M3。
    """
    hits = await hybrid_search(
        repo=repo, vectors=vectors, embedder=embedder,
        project_id=project_id, query=search_query, limit=max(1, limit) * 2,  # 多取些再筛 entity
        exact_query=exact_query,
    )
    out: list[GroundedTable] = []
    for h in hits:
        if h.type != "entity":
            continue
        page = await repo.get_page(project_id, h.slug)
        if page is None:
            continue
        sm = (page.frontmatter or {}).get("semantic_model")
        if sm:
            cols = [str(c.get("name", "")).strip() for c in (sm.get("columns") or [])]
            out.append(GroundedTable(
                slug=h.slug, title=page.title, score=h.score,
                columns=[c for c in cols if c],
                semantic_md=render_semantic_model_section(sm),
                has_semantics=True,
            ))
        else:
            # 没建语义模型的表:给 body 摘要兜底,列白名单为空(SQL 列校验只能软告警)
            out.append(GroundedTable(
                slug=h.slug, title=page.title, score=h.score,
                columns=[], semantic_md=(page.body or "")[:1500], has_semantics=False,
            ))
        if len(out) >= limit:
            break
    return out


@traced()
async def get_table_semantics(
    *, repo: WikiRepository, project_id: UUID, slug: str
) -> GroundedTable | None:
    """按 slug 取单张 entity 表的语义(agent 循环里"看某张表详情"用)。不存在/非 entity 返回 None。"""
    page = await repo.get_page(project_id, slug)
    if page is None or page.type != "entity":
        return None
    sm = (page.frontmatter or {}).get("semantic_model")
    if sm:
        cols = [str(c.get("name", "")).strip() for c in (sm.get("columns") or [])]
        return GroundedTable(
            slug=slug, title=page.title, columns=[c for c in cols if c],
            semantic_md=render_semantic_model_section(sm), has_semantics=True,
        )
    return GroundedTable(
        slug=slug, title=page.title, columns=[],
        semantic_md=(page.body or "")[:1500], has_semantics=False,
    )
