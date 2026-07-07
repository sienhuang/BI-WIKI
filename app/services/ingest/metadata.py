"""db-introspect 的归一契约(决策 #5)。

关键:introspect 产出的就是今天 `render_table_pages` 已经在吃的「表元数据 JSON」。
驱动(MetadataDriver)无论来自哪种引擎,都尽力填充同一个 `NormalizedTableMeta`(缺的留空),
再由 `to_table_json` 转成渲染器认识的 dict。引擎差异全关在驱动里,其余管线不感知引擎。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass
class Column:
    name: str
    type: str = ""
    comment: str | None = None
    nullable: bool = True
    is_pk: bool = False
    is_partition_key: bool = False
    position: int = 0


@dataclass
class TableRef:
    """一张表的定位(列举阶段产出,fetch 阶段消费)。"""

    db: str
    table: str
    raw: dict = field(default_factory=dict)   # 驱动私有的定位信息(schema/catalog 等)


@dataclass
class NormalizedTableMeta:
    """引擎无关的表元数据归一结构。驱动尽力填,缺的留空。"""

    db: str
    table: str
    comment: str | None = None
    columns: list[Column] = field(default_factory=list)
    partition_keys: list[str] = field(default_factory=list)
    primary_keys: list[str] = field(default_factory=list)
    table_type: str | None = None
    storage_format: str | None = None
    location: str | None = None
    owner: str | None = None
    properties: dict = field(default_factory=dict)   # 引擎私有属性兜底
    ddl: str | None = None                           # SHOW CREATE TABLE 原文(可选)


class MetadataDriver(Protocol):
    """怎么连、怎么读封在驱动里;provider 只做通用编排。"""

    dialect: str   # 'mysql'|'postgres'|'doris'|'kyuubi'|...

    async def list_tables(self, scope: dict) -> list[TableRef]: ...

    async def fetch_table(self, ref: TableRef) -> NormalizedTableMeta: ...


def to_table_json(meta: NormalizedTableMeta) -> dict:
    """把归一结构转成 render_table_pages 认识的「表元数据 JSON」dict(字段名对齐渲染器)。"""
    full = f"{meta.db}.{meta.table}" if meta.db else meta.table
    cols = [
        {
            "name": c.name,
            "type": c.type,
            "comment": c.comment,
            "position": c.position,
            "is_nullable": c.nullable,
            "is_partition_key": c.is_partition_key,
        }
        for c in meta.columns
    ]
    metadata = {
        "location": meta.location,
        "storage_format": meta.storage_format,
        "owner": meta.owner,
        "is_partitioned": bool(meta.partition_keys),
        "partition_keys": meta.partition_keys,
        **(meta.properties or {}),
    }
    out = {
        "databaseName": meta.db,
        "tableName": meta.table,
        "fullTableName": full,
        "tableType": meta.table_type or "table",
        "description": meta.comment or "",
        "columnCount": len(cols),
        "partitionKeys": meta.partition_keys,
        "primaryKeys": meta.primary_keys,
        "columns": cols,
        "metadata": metadata,
    }
    if meta.ddl:
        out["ddl"] = meta.ddl
    return out
