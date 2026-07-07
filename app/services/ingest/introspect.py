"""db-introspect 取源编排(决策 #5)。

它不是新管线,而是新「取源工具」:连库读元数据 → 归一 → 写快照 JSON + 建 Source(scan_key='db.table')
→ 复用现有 table-json ingest 路径(快照本身就是 render_table_pages 吃的表 JSON)。
落点与 `scheduled_import.scan_project` 同构:把「列 S3 对象」换成「列库里的表」,其余一致。

- 增量:按快照内容 hash 去重(get_source_by_hash 命中即未变 → 跳过,不重渲染)。
- 并发:沿用 IngestJobRunner 的上限。
- 引擎无关:差异全在可插拔的 MetadataDriver 里(见 metadata.py),本模块不感知引擎。
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import logging

from app.domain.models import Source
from app.domain.repository import WikiRepository
from app.infra.storage.base import ObjectStore
from app.services.ingest.metadata import (
    Column,
    MetadataDriver,
    NormalizedTableMeta,
    TableRef,
    to_table_json,
)

logger = logging.getLogger("biwiki.introspect")


async def introspect_to_sources(
    *,
    repo: WikiRepository,
    store: ObjectStore,
    project_id,
    driver: MetadataDriver,
    scope: dict | None = None,
) -> list[Source]:
    """列举 scope 内的表 → 逐表归一成表 JSON 快照 → 落主存储 + 建 Source(增量去重)。

    返回**本次新建**的 Source 列表(内容未变的表会被跳过,不在返回里)。
    """
    refs = await driver.list_tables(scope or {})
    created: list[Source] = []
    for ref in refs:
        meta = await driver.fetch_table(ref)
        snapshot = json.dumps([to_table_json(meta)], ensure_ascii=False, sort_keys=True)
        data = snapshot.encode("utf-8")
        content_hash = hashlib.sha256(data).hexdigest()

        # 增量:同内容已入库 → 跳过(不重复存储/渲染)
        if await repo.get_source_by_hash(project_id, content_hash) is not None:
            continue

        full = f"{meta.db}.{meta.table}" if meta.db else meta.table
        filename = f"{full}.json"
        object_key = f"{project_id}/{content_hash}/{filename}"
        await store.put(object_key, data)
        src = await repo.create_source(
            Source(
                project_id=project_id,
                filename=filename,
                object_key=object_key,
                hash=content_hash,
                size_bytes=len(data),
                scan_key=full,          # 'db.table' —— 同一张表的稳定标识
            )
        )
        created.append(src)
    return created


async def run_introspect(
    *,
    repo: WikiRepository,
    store: ObjectStore,
    runner,
    project_id,
    driver: MetadataDriver,
    scope: dict | None = None,
) -> list[Source]:
    """introspect_to_sources + 逐个排队 ingest(受 runner 并发上限约束)。返回新建 Source。"""
    created = await introspect_to_sources(
        repo=repo, store=store, project_id=project_id, driver=driver, scope=scope
    )
    for src in created:
        if not runner.has_capacity():
            logger.info("introspect %s: 在途 ingest 已达上限,余下留待下次", project_id)
            break
        await runner.schedule(project_id, src.id)
    return created


# ── Tier A:通用 SQL 驱动(information_schema / 标准 JDBC 反射)──
# best-effort:用 SQLAlchemy inspect 在线程里反射,覆盖 MySQL/Postgres/Doris(MySQL 协议)/Kyuubi(JDBC)等。
# 引擎特定富化(分区键/存储格式/owner)留待 Tier B 按需补。
class GenericSqlDriver:
    """据 DSN 用 SQLAlchemy 反射读元数据。同步反射跑在 to_thread,避免阻塞事件循环。"""

    def __init__(self, dsn: str) -> None:
        self._dsn = dsn
        self._dialect = dsn.split("+", 1)[0].split(":", 1)[0]   # 'postgresql'|'mysql'|...

    @property
    def dialect(self) -> str:
        return self._dialect

    def _engine(self):
        from sqlalchemy import create_engine
        return create_engine(self._dsn)

    async def list_tables(self, scope: dict) -> list[TableRef]:
        def _work() -> list[TableRef]:
            from sqlalchemy import inspect
            eng = self._engine()
            try:
                insp = inspect(eng)
                schemas = scope.get("schemas") or [None]
                include = set(scope.get("include_tables") or [])
                refs: list[TableRef] = []
                for sch in schemas:
                    for name in insp.get_table_names(schema=sch):
                        if include and name not in include:
                            continue
                        refs.append(TableRef(db=sch or "", table=name, raw={"schema": sch}))
                return refs
            finally:
                eng.dispose()

        return await asyncio.to_thread(_work)

    async def fetch_table(self, ref: TableRef) -> NormalizedTableMeta:
        def _work() -> NormalizedTableMeta:
            from sqlalchemy import inspect
            eng = self._engine()
            try:
                insp = inspect(eng)
                sch = ref.raw.get("schema")
                pk = set((insp.get_pk_constraint(ref.table, schema=sch) or {}).get(
                    "constrained_columns"
                ) or [])
                cols = []
                for i, c in enumerate(insp.get_columns(ref.table, schema=sch), 1):
                    cols.append(
                        Column(
                            name=c["name"],
                            type=str(c.get("type", "")),
                            comment=c.get("comment"),
                            nullable=bool(c.get("nullable", True)),
                            is_pk=c["name"] in pk,
                            position=i,
                        )
                    )
                try:
                    comment = (insp.get_table_comment(ref.table, schema=sch) or {}).get("text")
                except Exception:  # noqa: BLE001 - 某些引擎不支持表注释
                    comment = None
                return NormalizedTableMeta(
                    db=ref.db,
                    table=ref.table,
                    comment=comment,
                    columns=cols,
                    primary_keys=sorted(pk),
                    table_type="table",
                    properties={"dialect": self._dialect},
                )
            finally:
                eng.dispose()

        return await asyncio.to_thread(_work)


def build_dsn(config: dict, secret: str | None) -> str:
    """从连接配置 + 密钥拼同步 DSN。config: {engine,host,port,db,user,[dsn]}。"""
    if config.get("dsn"):
        return config["dsn"]   # 直接给完整 DSN(含 +driver)时优先用
    engine = config.get("engine", "postgresql")
    user = config.get("user", "")
    host = config.get("host", "localhost")
    port = config.get("port", "")
    db = config.get("db", "")
    auth = user + (f":{secret}" if secret else "")
    netloc = (f"{auth}@" if auth else "") + host + (f":{port}" if port else "")
    return f"{engine}://{netloc}/{db}"
