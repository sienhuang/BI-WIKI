"""任务(Job)查询路由。

  GET /api/v1/jobs/{job_id}            查单个任务状态/进度/结果
  GET /api/v1/projects/{pid}/jobs      列出某项目的任务
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_repo
from app.domain.models import Job
from app.domain.repository import WikiRepository

router = APIRouter(tags=["jobs"])


@router.get("/jobs/{job_id}", response_model=Job)
async def get_job(job_id: UUID, repo: WikiRepository = Depends(get_repo)) -> Job:
    job = await repo.get_job(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="job not found")
    return job


@router.get("/projects/{project_id}/jobs", response_model=list[Job])
async def list_jobs(
    project_id: UUID,
    limit: int = 100,
    offset: int = 0,
    repo: WikiRepository = Depends(get_repo),
) -> list[Job]:
    return await repo.list_jobs(project_id, limit=limit, offset=offset)
