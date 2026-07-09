"""自进化③:用户画像路由。

  POST /api/v1/projects/{pid}/profile/refine[?uid=]  → 提炼(uid 缺省=当前登录人)
  GET  /api/v1/projects/{pid}/profile[?uid=]         → 读画像(缺省=当前登录人)
  PATCH/api/v1/projects/{pid}/profile[?uid=]         → 用户编辑/锁字段/开关(可纠偏)

uid 缺省时取当前登录人(`principal.uid`)——「我的画像」前端无需关心 uid;
显式传 uid 可查看/提炼他人(供影子模式核对)。阶段 A 提炼、阶段 B 注入(受 profile_inject_enabled 门控)。
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.api.deps import get_llm_complete, get_principal, get_repo, verify_project_access
from app.config import get_settings
from app.domain.models import UserProfile, utcnow
from app.domain.repository import WikiRepository
from app.services.auth.base import Principal
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import config_from_settings
from app.services.profile.profiler import refine_user_profile

router = APIRouter(
    prefix="/projects/{project_id}",
    tags=["profile"],
    dependencies=[Depends(verify_project_access)],
)


class ProfileRefineResult(BaseModel):
    updated: bool                       # 是否真的更新了(未达 cadence / 失败时为 false)
    profile: UserProfile | None = None  # 更新后的画像(updated=false 时为当前画像或 None)


@router.post("/profile/refine", response_model=ProfileRefineResult, status_code=202)
async def refine_profile(
    project_id: UUID,
    uid: str | None = None,
    lookback_days: int | None = None,
    repo: WikiRepository = Depends(get_repo),
    llm_complete=Depends(get_llm_complete),
    principal: Principal = Depends(get_principal),
) -> ProfileRefineResult:
    """触发某 uid 的画像提炼(uid 缺省=当前登录人)。影子模式:只提炼存表,不注入回答。"""
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")
    owner_uid = uid or principal.uid
    s = get_settings()
    updated = await refine_user_profile(
        repo=repo,
        llm_complete=llm_complete,
        llm_config=config_from_settings(),
        prompts=PromptRegistry(repo),
        project_id=project_id,
        owner_uid=owner_uid,
        lookback_days=lookback_days if lookback_days is not None else s.profile_lookback_days,
        min_turns=s.profile_min_turns,
        min_support=s.profile_min_support,
        max_terms=s.profile_max_terms,
    )
    if updated is not None:
        return ProfileRefineResult(updated=True, profile=updated)
    # 未更新(cadence 未达 / LLM 失败):回读当前画像供参照
    current = await repo.get_user_profile(project_id, owner_uid)
    return ProfileRefineResult(updated=False, profile=current)


@router.get("/profile", response_model=UserProfile | None)
async def get_profile(
    project_id: UUID,
    uid: str | None = None,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> UserProfile | None:
    """读某 uid 当前画像(uid 缺省=当前登录人)。不存在返回 null。"""
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")
    return await repo.get_user_profile(project_id, uid or principal.uid)


class ProfilePatch(BaseModel):
    """用户可纠偏:只传要改的字段。locked_fields 里的字段自动提炼不再覆盖(§15.7 护栏)。"""

    enabled: bool | None = None
    locked_fields: list[str] | None = None
    role: str | None = None
    domains: list[str] | None = None
    terms: list[dict] | None = None
    style: str | None = None


@router.patch("/profile", response_model=UserProfile)
async def patch_profile(
    project_id: UUID,
    body: ProfilePatch,
    uid: str | None = None,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> UserProfile:
    """用户编辑自己的画像:开关/锁字段/改内容(uid 缺省=当前登录人)。

    updated_by='user',后续自动提炼尊重 locked_fields。
    """
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")
    owner_uid = uid or principal.uid
    prof = await repo.get_user_profile(project_id, owner_uid) or UserProfile(
        project_id=project_id, owner_uid=owner_uid
    )
    data = body.model_dump(exclude_none=True)
    for field in ("enabled", "locked_fields", "role", "domains", "terms", "style"):
        if field in data:
            setattr(prof, field, data[field])
    prof.version += 1
    prof.updated_at = utcnow()
    prof.updated_by = "user"
    return await repo.upsert_user_profile(prof)
