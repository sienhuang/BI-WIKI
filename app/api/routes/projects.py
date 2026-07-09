"""项目 REST 路由。

  POST /api/v1/projects            建项目
  GET  /api/v1/projects            列项目
  GET  /api/v1/projects/{id}       取项目(404 if missing)
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_principal, get_repo, verify_project_access
from app.api.schemas import ProjectCreate, ProjectUpdate
from app.domain.models import Project
from app.domain.repository import WikiRepository
from app.services.auth.base import Principal

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("", response_model=Project, status_code=201)
async def create_project(
    payload: ProjectCreate,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> Project:
    from app.services.quota import check_can_create_project

    await check_can_create_project(repo, principal.uid)  # 配额(超限抛 QuotaError → 403)
    project = Project(
        name=payload.name,
        schema_md=payload.schema_md,
        purpose_md=payload.purpose_md,
        owner_uid=principal.uid,  # 归属当前用户
        auto_ingest=payload.auto_ingest,
        glossary_mining=payload.glossary_mining,
    )
    return await repo.create_project(project)


@router.patch("/{project_id}", response_model=Project)
async def update_project(
    project_id: UUID,
    payload: ProjectUpdate,
    project: Project = Depends(verify_project_access),
    repo: WikiRepository = Depends(get_repo),
) -> Project:
    data = payload.model_dump(exclude_unset=True)   # 只改显式传入的字段
    if "auto_ingest" in data:
        await repo.set_auto_ingest(project_id, data["auto_ingest"])
    if "glossary_mining" in data:
        await repo.set_glossary_mining(project_id, data["glossary_mining"])
    if "scan_prefix" in data or "scan_interval_min" in data:
        await repo.set_scan_config(
            project_id,
            scan_prefix=data.get("scan_prefix", project.scan_prefix),
            scan_interval_min=data.get("scan_interval_min", project.scan_interval_min) or 0,
        )
    if "name" in data or "purpose_md" in data or "schema_md" in data:
        await repo.set_meta(
            project_id,
            name=data.get("name"),
            purpose_md=data.get("purpose_md"),
            schema_md=data.get("schema_md"),
        )
    updated = await repo.get_project(project_id)
    assert updated is not None
    return updated


@router.get("", response_model=list[Project])
async def list_projects(
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> list[Project]:
    return await repo.list_projects(owner_uid=principal.uid)  # 只看自己的


@router.get("/{project_id}", response_model=Project)
async def get_project(project: Project = Depends(verify_project_access)) -> Project:
    return project
