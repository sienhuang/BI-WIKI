"""页面 REST 路由(挂在某个 project 下)。

  GET    /api/v1/projects/{pid}/pages?type=&limit=&offset=   列页
  GET    /api/v1/projects/{pid}/pages/{slug}                 取页(404)
  PUT    /api/v1/projects/{pid}/pages/{slug}                 建或改页(upsert)
  DELETE /api/v1/projects/{pid}/pages/{slug}                 软删除(返回受影响反链)
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import (
    get_embedder,
    get_principal,
    get_repo,
    get_vectors,
    verify_project_access,
)
from app.api.schemas import PageUpsert
from app.domain.models import Page, PageRevision
from app.domain.repository import ConflictError, DeletedCascade, PageFilter, WikiRepository
from app.infra.vectors.base import VectorStore
from app.services.auth.base import Principal
from app.services.embedding import EmbeddingProvider
from app.services.graph.links import extract_wikilinks

router = APIRouter(
    prefix="/projects/{project_id}/pages",
    tags=["pages"],
    dependencies=[Depends(verify_project_access)],
)


async def _require_project(project_id: UUID, repo: WikiRepository) -> None:
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")


@router.get("", response_model=list[Page])
async def list_pages(
    project_id: UUID,
    type: str | None = None,
    q: str | None = None,
    limit: int = 100,
    offset: int = 0,
    repo: WikiRepository = Depends(get_repo),
) -> list[Page]:
    return await repo.list_pages(
        project_id, PageFilter(type=type, q=q, limit=limit, offset=offset)
    )


@router.get("/{slug}", response_model=Page)
async def get_page(project_id: UUID, slug: str, repo: WikiRepository = Depends(get_repo)) -> Page:
    page = await repo.get_page(project_id, slug)
    if page is None:
        raise HTTPException(status_code=404, detail="page not found")
    return page


@router.put("/{slug}", response_model=Page)
async def upsert_page(
    project_id: UUID,
    slug: str,
    payload: PageUpsert,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> Page:
    # 新建页(原本不存在)才计页面配额;编辑已有页不增计
    if await repo.get_page(project_id, slug) is None:
        from app.services.quota import check_can_add_page

        await check_can_add_page(repo, principal.uid)

    page = Page(
        project_id=project_id,
        slug=slug,
        type=payload.type,
        title=payload.title,
        body=payload.body,
        frontmatter=payload.frontmatter,
    )
    try:
        saved = await repo.upsert_page(
            page,
            expected_version=payload.expected_version,
            editor=principal.uid,
            reason="manual",
        )
        # 据正文 [[wikilink]] 重建该页出边,让手动建/改页(含「保存到 Wiki」)也连进图谱
        await repo.set_page_edges(project_id, saved.id, extract_wikilinks(saved.body))
        return saved
    except ConflictError as e:
        raise HTTPException(
            status_code=409,
            detail=f"版本冲突:他人已修改,当前版本 v{e.current_version},请刷新后重试",
        ) from e


@router.post("/{slug}/index")
async def index_page(
    project_id: UUID,
    slug: str,
    repo: WikiRepository = Depends(get_repo),
    vectors: VectorStore = Depends(get_vectors),
    embedder: EmbeddingProvider = Depends(get_embedder),
) -> dict:
    """手动建/改页后,经用户确认再把该页向量化(独立于保存,不 bump 版本)。

    保存(PUT)只落库与建图谱边;是否进向量索引由前端确认后单独调用本接口。
    """
    page = await repo.get_page(project_id, slug)
    if page is None:
        raise HTTPException(status_code=404, detail="page not found")
    # 复用 ingest 的向量化逻辑(分块尺寸同样走 INGEST_CHUNK_* 配置)
    from app.services.ingest.pipeline import _index_page

    try:
        await _index_page(vectors, embedder, project_id, page)
    except Exception as e:  # noqa: BLE001 - 用户主动建索引,失败需反馈而非静默
        raise HTTPException(status_code=500, detail=f"向量化失败: {e}") from e
    return {"slug": slug, "indexed": True}


@router.get("/{slug}/revisions", response_model=list[PageRevision])
async def list_revisions(
    project_id: UUID, slug: str, repo: WikiRepository = Depends(get_repo)
) -> list[PageRevision]:
    page = await repo.get_page(project_id, slug)
    if page is None:
        raise HTTPException(status_code=404, detail="page not found")
    return await repo.list_revisions(project_id, page.id)


@router.post("/{slug}/revisions/{version}/restore", response_model=Page)
async def restore_revision(
    project_id: UUID,
    slug: str,
    version: int,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> Page:
    page = await repo.get_page(project_id, slug)
    if page is None:
        raise HTTPException(status_code=404, detail="page not found")
    rev = await repo.get_revision(project_id, page.id, version)
    if rev is None:
        raise HTTPException(status_code=404, detail="revision not found")
    restored = Page(
        project_id=project_id, slug=slug, type=page.type,
        title=rev.title, body=rev.body, frontmatter=rev.frontmatter,
    )
    return await repo.upsert_page(restored, editor=principal.uid, reason="restore")


@router.delete("/{slug}", response_model=DeletedCascade)
async def delete_page(
    project_id: UUID,
    slug: str,
    repo: WikiRepository = Depends(get_repo),
    vectors: VectorStore = Depends(get_vectors),
) -> DeletedCascade:
    page = await repo.get_page(project_id, slug)
    if page is None:
        raise HTTPException(status_code=404, detail="page not found")
    cascade = await repo.delete_page(project_id, page.id)
    # 同步清理该页的向量,否则成为孤儿向量(占用空间、还会被去重误命中)
    try:
        await vectors.delete_page(str(project_id), str(page.id))
    except Exception:  # noqa: BLE001 - 库已软删成功为准;向量清理失败不应让删除请求失败
        pass
    return cascade
