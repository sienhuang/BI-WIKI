"""血缘查询路由 —— 独立「血缘」功能页用。

  GET /api/v1/projects/{pid}/lineage/table?name=&refresh=    表级上下游(按表名直查)
  GET /api/v1/projects/{pid}/lineage/field?ref=              字段级链路 SQL + 血缘链
  GET /api/v1/projects/{pid}/lineage/field/recursive?ref=    字段级跨任务递归血缘

表级走进程内缓存的表级血缘索引(全库递归 SQL 较重,懒加载一次复用;refresh=true 强制重载);
字段级实时连血缘库按 `schema.table.column` 重建。血缘库未配置一律降级为 enabled=false / 空,不抛。
表级不依赖是否已入库成 wiki 页 —— 血缘库里有的表都能查。
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel

from app.api.deps import verify_project_access
from app.services.lineage import (
    get_cached_index,
    get_field_logic_sql,
    get_recursive_lineage,
)

router = APIRouter(
    prefix="/projects/{project_id}/lineage",
    tags=["lineage"],
    dependencies=[Depends(verify_project_access)],
)


class LineageEdge(BaseModel):
    name: str          # 另一端表的全限定名(血缘库口径)
    field_edges: int   # 聚合的字段级边数(关系强度参考,降序)


class TableLineageResult(BaseModel):
    table: str                     # 查询的表名(裸名或全限定名均可)
    enabled: bool                  # 血缘库是否可用(否则空)
    upstream: list[LineageEdge]    # 流入「它」的表(上游)
    downstream: list[LineageEdge]  # 「它」流向的表(下游)


@router.get("/table", response_model=TableLineageResult)
async def table_lineage(
    project_id: UUID,
    name: str,
    request: Request,
    refresh: bool = False,
) -> TableLineageResult:
    """表级上下游血缘。name 可为裸表名(`foo`)或全限定名(`ml_ods.foo`),内部按裸名匹配。"""
    idx = await get_cached_index(request.app, refresh=refresh)
    up = idx.upstream(name, name)
    down = idx.downstream(name, name)
    return TableLineageResult(
        table=name, enabled=bool(idx),
        upstream=[LineageEdge(name=e.name, field_edges=e.field_edges) for e in up],
        downstream=[LineageEdge(name=e.name, field_edges=e.field_edges) for e in down],
    )


class FieldLineageResult(BaseModel):
    enabled: bool               # 血缘库是否可用
    target: dict | None         # 命中的目标字段元信息
    sql: str | None             # 重建的该字段整条链路 SQL(WITH … SELECT …)
    lineage: list[dict]         # 该字段的血缘链(源字段列表)
    error: str | None = None    # 降级原因(未配置等)


@router.get("/field", response_model=FieldLineageResult)
async def field_lineage(project_id: UUID, ref: str) -> FieldLineageResult:
    """字段级:ref = `schema.table.column` → 重建链路 SQL + 血缘链。字段不存在 → 404。"""
    try:
        r = await get_field_logic_sql(ref)
    except RuntimeError as e:  # 血缘库未配置 → 降级
        return FieldLineageResult(enabled=False, target=None, sql=None, lineage=[], error=str(e))
    except ValueError as e:    # 字段不存在
        raise HTTPException(status_code=404, detail=str(e))
    return FieldLineageResult(
        enabled=True, target=r.get("target"), sql=r.get("sql"), lineage=r.get("lineage") or [],
    )


@router.get("/field/recursive")
async def field_recursive(project_id: UUID, ref: str) -> list[dict]:
    """字段级跨任务递归血缘(不重建 SQL)。ref = `schema.table.column`。"""
    try:
        return await get_recursive_lineage(ref)
    except RuntimeError:
        return []
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
