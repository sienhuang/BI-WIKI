"""混合检索路由。

  POST /api/v1/projects/{pid}/search   {query, limit?, kw_weight?, vec_weight?}
  → 关键词+向量 加权 RRF 融合;是否先 LLM 改写查询由 SEARCH_REWRITE_ENABLED 把控。
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api.deps import (
    get_embedder,
    get_llm_complete,
    get_repo,
    get_vectors,
    verify_project_access,
)
from app.domain.repository import WikiRepository
from app.infra.vectors.base import VectorStore
from app.services.embedding import EmbeddingProvider
from app.services.llm.client import config_from_settings
from app.services.search.hybrid import SearchHit, hybrid_search
from app.services.search.rewrite import rewrite_query

router = APIRouter(
    prefix="/projects/{project_id}/search",
    tags=["search"],
    dependencies=[Depends(verify_project_access)],
)


class SearchRequest(BaseModel):
    query: str
    limit: int = 10
    # 加权 RRF 两路权重(可选);不传则用全局配置(默认 1:1)
    kw_weight: float | None = None
    vec_weight: float | None = None
    # 重要度阈值(可选):>0 时只搜页 weight ≥ 该值的页;不传用全局配置(默认 0=不限)
    min_weight: float | None = None


@router.post("", response_model=list[SearchHit])
async def search(
    project_id: UUID,
    payload: SearchRequest,
    repo: WikiRepository = Depends(get_repo),
    vectors: VectorStore = Depends(get_vectors),
    embedder: EmbeddingProvider = Depends(get_embedder),
    llm_complete=Depends(get_llm_complete),
) -> list[SearchHit]:
    # 是否 LLM 改写查询:统一走 rewrite_query(由 SEARCH_REWRITE_ENABLED 把控)。
    query, _ = await rewrite_query(
        llm_complete=llm_complete, llm_config=config_from_settings(),
        repo=repo, vectors=vectors, embedder=embedder,
        project_id=project_id, query=payload.query,
    )
    return await hybrid_search(
        repo=repo, vectors=vectors, embedder=embedder, project_id=project_id,
        query=query, limit=payload.limit,
        kw_weight=payload.kw_weight, vec_weight=payload.vec_weight,
        min_weight=payload.min_weight,
        exact_query=payload.query,   # 用户原始查询(改写前)做整段精准匹配
    )
