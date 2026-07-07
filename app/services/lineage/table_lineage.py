"""表级血缘索引:一次性从 Postgres 拉全部表→表边,在内存建上/下游索引。

退化逻辑(对齐 MetaWIKI p4_field_logic 的字段级思路):
  字段级边 field_lineage(target_field_id ← source_field_id)
  → 经 field→dataset 映射,聚合成 dataset→dataset
  → 只保留两端 dataset_type='table' 的物理表,即表级血缘。

名称匹配:血缘库里库名可能与采集元数据不同(如 `ml_ods` vs `ml_ods_dev`),
因此索引以**裸表名**(去库前缀、小写)为键;查询时用表名兜底匹配,展示用全限定名。
失败/未配置一律降级为空索引(不阻断 ingest)。
"""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass, field

log = logging.getLogger("biwiki.lineage")

# 回溯深度上限:防止血缘图里的环/异常导致递归爆炸(正常 SQL 嵌套远小于此)。
_MAX_DEPTH = 20

# 表级边构建(穿透中间集)。
# 关键:一张物理表的字段,直接来源往往是同一条 SQL 里的 CTE / subquery(非物理表),
# 真正的上游物理表还要再往上。若只取「两端都是 table」的直接边,会漏掉绝大部分血缘。
# 因此从每个「目标=物理表」的字段出发,沿 source 上溯,**跳过非 table 的中间集**,
# 直到 source 落在另一张物理表,即得到 源表 → 目标表 的真实血缘边(按字段路径数计强度)。
_TABLE_EDGES_SQL = """
with recursive walk as (
  -- 种子:目标字段属于物理表的每条字段级边
  select l.source_field_id, tf.dataset_id as tgt_ds, 1 as depth
  from {schema}.field_lineage l
  join {schema}.field   tf on tf.field_id = l.target_field_id
  join {schema}.dataset td on td.dataset_id = tf.dataset_id and td.dataset_type = 'table'
  union all
  -- 扩展:当前 source 仍是中间集(非 table)时,继续沿它的 source 上溯
  select l.source_field_id, w.tgt_ds, w.depth + 1
  from walk w
  join {schema}.field   cf on cf.field_id = w.source_field_id
  join {schema}.dataset cd on cd.dataset_id = cf.dataset_id and cd.dataset_type <> 'table'
  join {schema}.field_lineage l on l.target_field_id = w.source_field_id
  where w.depth < {max_depth}
)
select
  sd.dataset_name as src_name,
  td.dataset_name as tgt_name,
  count(*)        as field_edges
from walk w
join {schema}.field   sf on sf.field_id = w.source_field_id
join {schema}.dataset sd on sd.dataset_id = sf.dataset_id and sd.dataset_type = 'table'
join {schema}.dataset td on td.dataset_id = w.tgt_ds
where sd.dataset_id <> w.tgt_ds
group by 1, 2
"""


def _bare(name: str | None, obj: str | None = None) -> str:
    """裸表名:优先 object_name,否则取 dataset_name 最后一段;小写。"""
    raw = (obj or "").strip() or (name or "").strip()
    return raw.split(".")[-1].lower()


@dataclass(frozen=True)
class TableEdge:
    """一条表级血缘边的「另一端」。"""

    name: str          # 另一端的全限定名(血缘库口径,如 ml_ods.foo)
    field_edges: int   # 该方向上聚合的字段级边数(强度参考)


@dataclass
class TableLineageIndex:
    """裸表名 → 上/下游边列表。look-up 用裸名,展示用全限定名。"""

    up: dict[str, list[TableEdge]] = field(default_factory=dict)    # 谁流入「我」(我的上游)
    down: dict[str, list[TableEdge]] = field(default_factory=dict)  # 「我」流向谁(我的下游)

    def upstream(self, table: str | None, full_name: str | None = None) -> list[TableEdge]:
        return self.up.get(_bare(full_name, table), [])

    def downstream(self, table: str | None, full_name: str | None = None) -> list[TableEdge]:
        return self.down.get(_bare(full_name, table), [])

    def __bool__(self) -> bool:
        return bool(self.up or self.down)

    @classmethod
    def from_rows(cls, rows: list[dict]) -> "TableLineageIndex":
        up: dict[str, list[TableEdge]] = {}
        down: dict[str, list[TableEdge]] = {}
        for r in rows:
            src_name = (r.get("src_name") or "").strip()
            tgt_name = (r.get("tgt_name") or "").strip()
            src_key = _bare(src_name, r.get("src_obj"))
            tgt_key = _bare(tgt_name, r.get("tgt_obj"))
            # 过滤血缘库里的脏数据:空名 / 空裸键(解析残留的匿名数据集)
            if not src_name or not tgt_name or not src_key or not tgt_key:
                continue
            fe = int(r.get("field_edges") or 0)
            # src → tgt:对 src 是下游,对 tgt 是上游
            down.setdefault(src_key, []).append(TableEdge(name=tgt_name, field_edges=fe))
            up.setdefault(tgt_key, []).append(TableEdge(name=src_name, field_edges=fe))
        # 强度降序,稳定可读
        for d in (up, down):
            for k in d:
                d[k].sort(key=lambda e: (-e.field_edges, e.name))
        return cls(up=up, down=down)


def build_lineage_dsn() -> str | None:
    """解析血缘库 DSN。优先 settings.lineage_dsn;否则用 MetaWIKI 的 BIRAG_PG_* 环境变量拼。

    返回 asyncpg 可用的 DSN;无任何配置时返回 None(→ 血缘功能关闭,降级为占位)。
    """
    from app.config import get_settings

    dsn = (get_settings().lineage_dsn or "").strip()
    if dsn:
        # asyncpg 不认 SQLAlchemy 的 +asyncpg 后缀,去掉。
        return dsn.replace("+asyncpg", "")
    # 兜底:从 BIRAG_PG_* 拼(与 MetaWIKI .env 对齐)
    if os.environ.get("BIRAG_PG_DSN"):
        return None  # libpq keyword 形式 asyncpg 不直接吃,交给显式 lineage_dsn
    host = os.environ.get("BIRAG_PG_HOST")
    if not host:
        return None
    user = os.environ.get("BIRAG_PG_USER", "postgres")
    pwd = os.environ.get("BIRAG_PG_PASSWORD", "")
    port = os.environ.get("BIRAG_PG_PORT", "5432")
    db = os.environ.get("BIRAG_PG_DB", "metadata_kb")
    return f"postgresql://{user}:{pwd}@{host}:{port}/{db}"


async def get_cached_index(app, *, refresh: bool = False) -> TableLineageIndex:
    """进程内缓存表级血缘索引:全库递归 SQL 较重,懒加载一次挂到 app.state 复用。

    供在线查询「某表上下游」接口用(与 ingest 那次一次性加载分离)。refresh=True 强制重载
    (血缘库更新后手动刷新)。加锁避免并发首次请求重复触发重 SQL。
    """
    import asyncio

    lock = getattr(app.state, "_lineage_lock", None)
    if lock is None:
        lock = asyncio.Lock()
        app.state._lineage_lock = lock
    async with lock:
        idx = getattr(app.state, "lineage_index", None)
        if idx is None or refresh:
            idx = await load_table_lineage_index()
            app.state.lineage_index = idx
    return idx


async def load_table_lineage_index(
    dsn: str | None = None, schema: str | None = None
) -> TableLineageIndex:
    """连血缘库、跑表级聚合、建索引。任何异常都降级为空索引(不抛)。"""
    from app.config import get_settings

    dsn = dsn or build_lineage_dsn()
    if not dsn:
        log.warning("表级血缘未启用:未配置 LINEAGE_DSN(且无 BIRAG_PG_* 兜底)。")
        return TableLineageIndex()
    schema = schema or (get_settings().lineage_schema or "lineage")
    try:
        import asyncpg
    except ImportError:
        log.warning("表级血缘不可用:未安装 asyncpg。")
        return TableLineageIndex()
    conn = None
    try:
        conn = await asyncpg.connect(dsn)
        rows = await conn.fetch(_TABLE_EDGES_SQL.format(schema=schema, max_depth=_MAX_DEPTH))
        idx = TableLineageIndex.from_rows([dict(r) for r in rows])
        log.info(
            "表级血缘已加载:%d 条边(上游键 %d / 下游键 %d),schema=%s",
            len(rows), len(idx.up), len(idx.down), schema,
        )
        return idx
    except Exception as e:  # noqa: BLE001 - 血缘是增量信息,连不上不应阻断 ingest
        # 不再静默吞掉:记成警告,便于定位「为什么没血缘」。
        log.warning("表级血缘加载失败(降级为空索引):%s", e)
        return TableLineageIndex()
    finally:
        if conn is not None:
            await conn.close()
