"""当前用户的用量与配额。"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.deps import get_principal, get_repo
from app.domain.repository import WikiRepository
from app.services.auth.base import Principal
from app.services.quota import Usage, compute_usage

router = APIRouter(tags=["usage"])


@router.get("/usage", response_model=Usage)
async def usage(
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> Usage:
    return await compute_usage(repo, principal.uid)
