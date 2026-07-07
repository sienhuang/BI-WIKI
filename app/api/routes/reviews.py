"""审阅项(Review)路由。

  GET  /api/v1/projects/{pid}/reviews?status=open|resolved   列出审阅项
  POST /api/v1/projects/{pid}/reviews/{rid}/resolve          解决(选择一个预设动作)
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.api.deps import (
    get_embedder,
    get_principal,
    get_repo,
    get_vectors,
    verify_project_access,
)
from app.domain.models import ReviewItem, ReviewStatus
from app.domain.repository import WikiRepository
from app.infra.vectors.base import VectorStore
from app.services.auth.base import Principal
from app.services.embedding import EmbeddingProvider
from app.services.review_apply import apply_create_glossary, apply_create_page

router = APIRouter(
    prefix="/projects/{project_id}/reviews",
    tags=["reviews"],
    dependencies=[Depends(verify_project_access)],
)

# 触发「建页」反哺的动作标签(英文 Create Page / 中文 建页)
_CREATE_ACTIONS = {"Create Page", "建页", "建页面"}
# 触发「建 glossary 词条」的动作标签(自进化④)
_CREATE_GLOSSARY_ACTIONS = {"建词条", "Create Glossary"}


class ReviewResolve(BaseModel):
    action: str   # 必须是该 review 的 options 之一(options 为空时不限制)


class ReviewResolveResult(BaseModel):
    review: ReviewItem
    created_slug: str | None = None   # 若动作触发了建页,返回新页 slug


@router.get("", response_model=list[ReviewItem])
async def list_reviews(
    project_id: UUID,
    status: ReviewStatus | None = None,
    repo: WikiRepository = Depends(get_repo),
) -> list[ReviewItem]:
    return await repo.list_reviews(project_id, status)


@router.post("/{review_id}/resolve", response_model=ReviewResolveResult)
async def resolve_review(
    project_id: UUID,
    review_id: UUID,
    payload: ReviewResolve,
    repo: WikiRepository = Depends(get_repo),
    embedder: EmbeddingProvider = Depends(get_embedder),
    vectors: VectorStore = Depends(get_vectors),
    principal: Principal = Depends(get_principal),
) -> ReviewResolveResult:
    review = await repo.get_review(project_id, review_id)
    if review is None:
        raise HTTPException(status_code=404, detail="review not found")
    # 防止 LLM 幻觉式自定义动作:有预设 options 时,只接受其中之一
    if review.options and payload.action not in review.options:
        raise HTTPException(
            status_code=400,
            detail=f"action 必须是 {review.options} 之一",
        )

    # 反哺:建页 / 建词条动作 → 用 review 内容真的落一个 wiki 页(+ 建边 + 向量化)
    created_slug: str | None = None
    if payload.action in _CREATE_GLOSSARY_ACTIONS:
        created_slug = await apply_create_glossary(
            repo=repo, embedder=embedder, vectors=vectors,
            project_id=project_id, review=review, editor=principal.uid,
        )
    elif payload.action in _CREATE_ACTIONS:
        created_slug = await apply_create_page(
            repo=repo, embedder=embedder, vectors=vectors,
            project_id=project_id, review=review, editor=principal.uid,
        )

    resolved = await repo.resolve_review(project_id, review_id, payload.action)
    assert resolved is not None
    return ReviewResolveResult(review=resolved, created_slug=created_slug)
