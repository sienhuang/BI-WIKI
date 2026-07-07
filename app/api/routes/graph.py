"""知识图谱路由。

  GET /api/v1/projects/{pid}/graph?focus=&depth=          图快照(全图或子图)
  GET /api/v1/projects/{pid}/pages/{slug}/related?k=      某页的关联推荐(4 信号)
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.deps import get_repo, verify_project_access
from app.domain.repository import PageFilter, WikiRepository
from app.services.graph.build import GraphData, graph_snapshot
from app.services.graph.relevance import RelatedPage, related_pages

router = APIRouter(
    prefix="/projects/{project_id}",
    tags=["graph"],
    dependencies=[Depends(verify_project_access)],
)

_MAX_PAGES = 100_000  # 取全量页建图;规模化时改增量/缓存


@router.get("/graph", response_model=GraphData)
async def get_graph(
    project_id: UUID,
    focus: str | None = None,
    depth: int = 1,
    repo: WikiRepository = Depends(get_repo),
) -> GraphData:
    pages = await repo.list_pages(project_id, PageFilter(limit=_MAX_PAGES))
    edges = await repo.list_edges(project_id)
    return graph_snapshot(pages, edges, focus=focus, depth=depth)


@router.get("/pages/{slug}/related", response_model=list[RelatedPage])
async def get_related(
    project_id: UUID,
    slug: str,
    k: int = 10,
    repo: WikiRepository = Depends(get_repo),
) -> list[RelatedPage]:
    pages = await repo.list_pages(project_id, PageFilter(limit=_MAX_PAGES))
    edges = await repo.list_edges(project_id)
    return related_pages(pages, edges, slug, k=k)
