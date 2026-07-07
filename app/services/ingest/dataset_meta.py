"""数据集元信息查询:从 metadata_kb.datasets 按 dataSetId 取「可分析维度 + 底层表 + 定义 SQL」。

指标(metric)挂在某个 dataSetId 上;chart-index 只带了少量 filter,而数据集本身揭示了**全部可拆维度**
(placeholders:country/channel/os/user_type…)、事实/维表、以及定义 SQL。这些是指标建模(引导分析 + NL2SQL)的关键料。

连接复用血缘库 DSN(settings.lineage_dsn → metadata_kb);连不上/无配置一律降级为空 dict,不阻断。
"""

from __future__ import annotations

import json
import logging

from app.services.lineage.table_lineage import build_lineage_dsn

log = logging.getLogger(__name__)

_SQL = """
    SELECT dataset_id, set_name, set_type, wide_table,
           fact_tables, dim_tables, tables, placeholders, set_sql
    FROM datasets
    WHERE dataset_id = ANY($1::text[])
"""


def _as_json(v):
    if isinstance(v, (list, dict)):
        return v
    if isinstance(v, str):
        try:
            return json.loads(v)
        except (json.JSONDecodeError, ValueError):
            return v
    return v


async def fetch_datasets(dataset_ids) -> dict[str, dict]:
    """按 dataSetId 批量取数据集元信息。返回 {dataset_id: {wide_table, fact_tables, dim_tables,
    tables, placeholders, set_sql, set_name}}。失败/无配置 → 空 dict(不抛)。"""
    ids = sorted({str(x).strip() for x in (dataset_ids or []) if str(x).strip()})
    if not ids:
        return {}
    dsn = build_lineage_dsn()
    if not dsn:
        log.warning("数据集元信息未启用:未配置 LINEAGE_DSN。")
        return {}
    try:
        import asyncpg
    except ImportError:
        log.warning("数据集元信息不可用:未安装 asyncpg。")
        return {}
    conn = None
    try:
        conn = await asyncpg.connect(dsn)
        rows = await conn.fetch(_SQL, ids)
        out: dict[str, dict] = {}
        for r in rows:
            d = dict(r)
            for k in ("fact_tables", "dim_tables", "tables", "placeholders"):
                d[k] = _as_json(d.get(k))
            out[str(d["dataset_id"])] = d
        log.info("数据集元信息已加载:%d/%d 个 dataSetId 命中。", len(out), len(ids))
        return out
    except Exception as e:  # noqa: BLE001 - 增量信息,连不上不阻断
        log.warning("数据集元信息加载失败(降级为空):%s", e)
        return {}
    finally:
        if conn is not None:
            await conn.close()
