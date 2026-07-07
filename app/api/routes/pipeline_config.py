"""动态 Ingest Pipeline 配置 API:prompt 模板 + recipe 流程(项目级覆盖)。

  GET  /projects/{id}/prompts/{key}                    取当前生效 prompt(项目/全局/代码兜底)
  PUT  /projects/{id}/prompts/{key}                    落新 version 并置 active
  POST /projects/{id}/prompts/{key}/activate/{version} A/B 切版本
  GET  /projects/{id}/recipes/{name}                   取当前生效 recipe(DB 或代码默认)
  PUT  /projects/{id}/recipes/{name}                   落新 version 并置 active

解析优先级:项目 active → 全局默认 → 代码内置常量(prompts.py / recipe.py)。
"""

from __future__ import annotations

import os
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.api.deps import get_job_runner, get_principal, get_repo, get_store, verify_project_access
from app.domain.models import PipelineRecipe, PromptTemplate, SourceConnection
from app.domain.repository import WikiRepository
from app.infra.storage.base import ObjectStore
from app.services.auth.base import Principal
from app.services.ingest.introspect import GenericSqlDriver, build_dsn, run_introspect
from app.services.ingest.prompt_registry import known_categories, known_keys, render_default
from app.services.ingest.recipe import DEFAULT_RECIPES
from app.services.ingest.runner import IngestJobRunner

router = APIRouter(
    prefix="/projects/{project_id}",
    tags=["pipeline-config"],
    dependencies=[Depends(verify_project_access)],
)


async def _require_project(project_id: UUID, repo: WikiRepository) -> None:
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")


# ── prompts ──
class PromptResolved(BaseModel):
    key: str
    body: str
    version: int
    active: bool
    source: str   # "project" | "code-default"


class PromptUpsert(BaseModel):
    body: str
    notes: str = ""


@router.get("/prompt-categories")
async def list_prompt_categories(
    project_id: UUID,
    repo: WikiRepository = Depends(get_repo),
) -> dict[str, list[str]]:
    """枚举所有 prompt 域及其 key(供前端按域分组展示)。"""
    await _require_project(project_id, repo)
    return {c: known_keys(c) for c in known_categories()}


@router.get("/prompts/{category}/{key}", response_model=PromptResolved)
async def get_prompt(
    project_id: UUID,
    category: str,
    key: str,
    repo: WikiRepository = Depends(get_repo),
) -> PromptResolved:
    await _require_project(project_id, repo)
    if key not in known_keys(category):
        raise HTTPException(status_code=404, detail=f"unknown prompt: {category}/{key}")
    tmpl = await repo.get_active_prompt(project_id, key, category)
    if tmpl is not None:
        return PromptResolved(
            key=key, body=tmpl.body, version=tmpl.version, active=tmpl.active, source="project"
        )
    # 无 DB 覆盖 → 展示代码内置默认(空变量渲染出骨架)
    return PromptResolved(
        key=key, body=render_default(category, key, {}), version=0, active=True, source="code-default"
    )


@router.put("/prompts/{category}/{key}", response_model=PromptTemplate)
async def put_prompt(
    project_id: UUID,
    category: str,
    key: str,
    payload: PromptUpsert,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> PromptTemplate:
    await _require_project(project_id, repo)
    if key not in known_keys(category):
        raise HTTPException(status_code=404, detail=f"unknown prompt: {category}/{key}")
    return await repo.upsert_prompt(
        project_id, key, payload.body, notes=payload.notes, created_by=principal.uid,
        category=category,
    )


@router.post("/prompts/{category}/{key}/activate/{version}", response_model=PromptTemplate)
async def activate_prompt(
    project_id: UUID,
    category: str,
    key: str,
    version: int,
    repo: WikiRepository = Depends(get_repo),
) -> PromptTemplate:
    await _require_project(project_id, repo)
    out = await repo.activate_prompt(project_id, key, version, category)
    if out is None:
        raise HTTPException(status_code=404, detail=f"no such prompt version: {category}/{key} v{version}")
    return out


# ── recipes ──
class RecipeResolved(BaseModel):
    name: str
    spec: dict
    version: int
    source: str   # "project" | "code-default"


class RecipeUpsert(BaseModel):
    spec: dict    # {"steps": [{"use": "...", ...cfg}, ...]}


@router.get("/recipes/{name}", response_model=RecipeResolved)
async def get_recipe(
    project_id: UUID,
    name: str,
    repo: WikiRepository = Depends(get_repo),
) -> RecipeResolved:
    await _require_project(project_id, repo)
    db = await repo.get_recipe(project_id, name)
    if db is not None:
        return RecipeResolved(name=name, spec=db.spec, version=db.version, source="project")
    default = DEFAULT_RECIPES.get(name)
    if default is None:
        raise HTTPException(status_code=404, detail=f"unknown recipe: {name}")
    return RecipeResolved(
        name=name, spec={"steps": default.steps}, version=0, source="code-default"
    )


@router.put("/recipes/{name}", response_model=PipelineRecipe)
async def put_recipe(
    project_id: UUID,
    name: str,
    payload: RecipeUpsert,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> PipelineRecipe:
    await _require_project(project_id, repo)
    steps = (payload.spec or {}).get("steps")
    if not isinstance(steps, list) or not steps:
        raise HTTPException(status_code=422, detail="spec.steps 必须是非空列表")
    return await repo.upsert_recipe(project_id, name, payload.spec, created_by=principal.uid)


# ── source_connection(db-introspect 取源连接)──
class ConnectionCreate(BaseModel):
    provider: str = "db-introspect"
    config: dict = {}          # engine/host/port/db/user/scope/dsn(无密码)
    secret_ref: str | None = None
    scan_interval_min: int = 0


@router.get("/connections", response_model=list[SourceConnection])
async def list_connections(
    project_id: UUID, repo: WikiRepository = Depends(get_repo)
) -> list[SourceConnection]:
    await _require_project(project_id, repo)
    return await repo.list_connections(project_id)


@router.post("/connections", response_model=SourceConnection, status_code=201)
async def create_connection(
    project_id: UUID,
    payload: ConnectionCreate,
    repo: WikiRepository = Depends(get_repo),
) -> SourceConnection:
    await _require_project(project_id, repo)
    return await repo.create_connection(
        SourceConnection(
            project_id=project_id,
            provider=payload.provider,
            config=payload.config,
            secret_ref=payload.secret_ref,
            scan_interval_min=payload.scan_interval_min,
        )
    )


@router.delete("/connections/{conn_id}", status_code=204)
async def delete_connection(
    project_id: UUID, conn_id: UUID, repo: WikiRepository = Depends(get_repo)
) -> None:
    await _require_project(project_id, repo)
    if not await repo.delete_connection(project_id, conn_id):
        raise HTTPException(status_code=404, detail="connection not found")


class IntrospectResult(BaseModel):
    created: list[str]     # 新建/变更的 Source 文件名(db.table.json)
    count: int


@router.post("/connections/{conn_id}/introspect", response_model=IntrospectResult)
async def trigger_introspect(
    project_id: UUID,
    conn_id: UUID,
    repo: WikiRepository = Depends(get_repo),
    store: ObjectStore = Depends(get_store),
    runner: IngestJobRunner = Depends(get_job_runner),
) -> IntrospectResult:
    """连库读元数据 → 归一为表 JSON 快照 → 建 Source 并排队 ingest(增量,未变跳过)。"""
    await _require_project(project_id, repo)
    conn = await repo.get_connection(project_id, conn_id)
    if conn is None:
        raise HTTPException(status_code=404, detail="connection not found")
    if conn.provider != "db-introspect":
        raise HTTPException(status_code=400, detail=f"不支持的 provider: {conn.provider}")
    secret = os.environ.get(conn.secret_ref) if conn.secret_ref else None
    driver = GenericSqlDriver(build_dsn(conn.config, secret))
    try:
        created = await run_introspect(
            repo=repo, store=store, runner=runner, project_id=project_id,
            driver=driver, scope=conn.config.get("scope") or {},
        )
    except Exception as e:  # noqa: BLE001 - 连库/反射失败回报给调用方,不 500
        raise HTTPException(status_code=502, detail=f"introspect 失败:{e}")
    return IntrospectResult(created=[s.filename for s in created], count=len(created))
