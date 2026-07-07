"""当前登录身份。前端用它显示用户、确认后端认到的归属标识。"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.deps import get_principal
from app.services.auth.base import Principal

router = APIRouter(tags=["auth"])


@router.get("/me", response_model=Principal)
async def me(principal: Principal = Depends(get_principal)) -> Principal:
    return principal
