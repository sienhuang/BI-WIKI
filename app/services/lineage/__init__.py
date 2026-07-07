"""血缘服务:表级(退化聚合)+ 字段级链路 SQL 重建,同库同配置(lineage schema)。

- 表级(table_lineage):字段级血缘 → 按「数据集 → 数据集」聚合、只留物理表,供表页渲染。
- 字段级(field_logic):给定 `schema.table.column`,从完整 JobModel ER 模型重建
  最小化 `WITH … SELECT`(该字段的整条链路口径 SQL)+ 跨任务递归血缘。
"""

from app.services.lineage.field_logic import (
    FieldLogicExtractor,
    get_field_logic_sql,
    get_recursive_lineage,
)
from app.services.lineage.table_lineage import (
    TableEdge,
    TableLineageIndex,
    build_lineage_dsn,
    get_cached_index,
    load_table_lineage_index,
)

__all__ = [
    "TableEdge",
    "TableLineageIndex",
    "build_lineage_dsn",
    "get_cached_index",
    "load_table_lineage_index",
    "FieldLogicExtractor",
    "get_field_logic_sql",
    "get_recursive_lineage",
]
