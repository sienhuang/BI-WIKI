"""知识库二次提炼路由。

  POST /api/v1/projects/{pid}/refine?mode=governance
  → 异步触发:立即返回 Job(pending),后台跑 RefineAgent,轮询 GET /jobs/{id} 看进度。
  P1 仅 mode=governance(纯规则治理扫描,零 LLM)。
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.api.deps import get_refine_runner, get_repo, verify_project_access
from app.domain.models import Job
from app.domain.repository import WikiRepository
from app.services.refine.runner import RefineJobRunner

router = APIRouter(
    prefix="/projects/{project_id}",
    tags=["refine"],
    dependencies=[Depends(verify_project_access)],
)


class RefineTrigger(BaseModel):
    slugs: list[str] = []   # 靶向:只提炼这些 slug 的页(空=全量)。供 eval→refine 闭环补薄弱页。


@router.post("/refine", response_model=Job, status_code=202)
async def trigger_refine(
    project_id: UUID,
    mode: str = "governance",
    limit: int = 0,
    body: RefineTrigger | None = None,
    repo: WikiRepository = Depends(get_repo),
    runner: RefineJobRunner = Depends(get_refine_runner),
) -> Job:
    """异步触发知识库二次提炼。

    - mode=governance:纯规则治理扫描(零 LLM)。
    - mode=refine:聚类 + 逐簇 LLM 提炼跨表知识(受 token 预算约束)。
    - mode=modeling:逐表 LLM 生成 NL2SQL 语义模型并写回 entity。
    - limit>0:只处理前 N 个高优先级 簇/表(快速试跑用;0=不限,全量)。
    - body.slugs 非空:靶向只提炼这些页(与 limit 可叠加;governance 忽略 slugs)。
    """
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")
    if mode not in ("governance", "refine", "modeling", "metric_modeling"):
        raise HTTPException(
            status_code=400, detail=f"支持 governance | refine | modeling | metric_modeling,收到:{mode}")
    slugs = body.slugs if body else None
    return await runner.schedule(project_id, mode, limit=max(0, limit), only_slugs=slugs)
