"""LLM 查询改写:用相关 concept(业务词表/领域知识)作上下文,把用户查询改写得更利于检索。

动机:业务名(无尽对决/决胜巅峰/MLBB)与真实库表标识(ml_ods.*)之间是多跳语义关系,
既不在 slug 里也不在表内容里,字面/向量都对不上。让 LLM 先读相关 concept(用户手工维护的
自由文本词表),把查询里的业务名**展开成对应的库名/库前缀/英文名/同义词**,再走正常检索——
查询里自带了真实标识,排序自然就对了,不需要任何路由/加权。

只改写、不回答;失败一律降级为原查询(不阻断检索)。
"""

from __future__ import annotations

from typing import Awaitable, Callable
from uuid import UUID

from app.config import get_settings
from app.domain.repository import PageFilter, WikiRepository
from app.infra.vectors.base import VectorStore
from app.services.embedding import EmbeddingProvider
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.types import ChatMessage, LLMConfig, Role
from app.services.search.tokenize import tokenize

LlmComplete = Callable[[LLMConfig, list[ChatMessage]], Awaitable[str]]

# 改写器 system / user 提示已外化到 PromptRegistry(category='search',key='rewrite'/'rewrite_user'),
# 可经 DB 项目级覆盖在线改;代码默认种子见 prompt_registry._rewrite_system_default。


async def _glossary_context(
    *, repo: WikiRepository, project_id: UUID, query: str, k: int, max_chars: int = 1500,
) -> tuple[str, list[str]]:
    """取 glossary 词表页拼成上下文。返回 (上下文文本, 用到的 slug)。

    **只在 glossary 页里挑**,不和全库一起排名——词表是小而精的策展集,若放进全库 hybrid 排序,
    很容易被海量 entity/concept 稀释到候选窗口之外,反而进不了上下文。这里直接取 glossary 页:
    数量 ≤ k 就全用;多了再按与查询的字面重合度排序取前 k(词表通常就几页,代价极低)。
    """
    pages = await repo.list_pages(project_id, PageFilter(type="glossary", limit=200))
    if not pages:
        return "", []
    if len(pages) > k:
        toks = [t.lower() for t in tokenize(query)]
        def _rel(p) -> int:
            text = f"{p.title} {p.body}".lower()
            return sum(text.count(t) for t in toks)
        pages = sorted(pages, key=_rel, reverse=True)[:k]
    used = [p.slug for p in pages]
    parts = [f"## {p.title}\n{p.body[:max_chars]}" for p in pages]
    return "\n\n".join(parts), used


async def rewrite_query(
    *,
    llm_complete: LlmComplete,
    llm_config: LLMConfig,
    repo: WikiRepository,
    vectors: VectorStore,
    embedder: EmbeddingProvider,
    project_id: UUID,
    query: str,
    force: bool = False,
    k_concepts: int | None = None,
) -> tuple[str, list[str]]:
    """**统一入口**:按后端配置 `SEARCH_REWRITE_ENABLED` 决定是否改写,把「开关 + 改写」合在一处。

    - 默认按 env 开关:关 → 原样返回 (query, []);开 → 用相关 concept 让 LLM 改写。
    - `force=True`:绕过开关强制改写(测试 / 需要无视全局开关时用)。
    /search 与 chat 都调它,保证「是否改写」只有一个由 env 把控的开关,行为一致。
    返回 (改写后的查询, 用作上下文的 concept slug 列表)。无相关 concept / 失败 → 原查询。
    """
    s = get_settings()
    if not force and not s.search_rewrite_enabled:
        return query, []
    k = s.search_rewrite_concepts if k_concepts is None else k_concepts
    context, used = await _glossary_context(repo=repo, project_id=project_id, query=query, k=k)
    if not context:
        return query, []
    reg = PromptRegistry(repo)
    sys_prompt = await reg.render(project_id, "rewrite", {}, "search")
    user = await reg.render(project_id, "rewrite_user", {"context": context, "query": query}, "search")
    try:
        out = await llm_complete(
            llm_config,
            [ChatMessage(role=Role.system, content=sys_prompt), ChatMessage(role=Role.user, content=user)],
        )
    except Exception:  # noqa: BLE001 - 改写失败不阻断检索
        return query, used
    rewritten = (out or "").strip().splitlines()[0].strip() if out else ""
    print("#########")
    print(rewritten)
    return (rewritten or query), used
