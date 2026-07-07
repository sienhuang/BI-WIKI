"""P3 db-introspect:归一驱动 → 表 JSON 快照 → Source → 复用 table-json ingest。

用 FakeDriver 验证编排(不连真库):快照是合法表 JSON、增量去重、且能走完 ingest 出表页。
"""

from __future__ import annotations

import json

import pytest_asyncio

from app.services.ingest.introspect import build_dsn, introspect_to_sources, run_introspect
from app.services.ingest.metadata import Column, NormalizedTableMeta, TableRef, to_table_json
from app.services.ingest.pipeline import ingest_source
from app.services.ingest.table_render import looks_like_table_json
from app.services.llm.types import LLMConfig


class FakeDriver:
    """返回固定的两张表元数据,不连库。"""

    dialect = "postgresql"

    def __init__(self, metas: list[NormalizedTableMeta]):
        self._metas = {m.table: m for m in metas}

    async def list_tables(self, scope: dict) -> list[TableRef]:
        return [TableRef(db=m.db, table=m.table) for m in self._metas.values()]

    async def fetch_table(self, ref: TableRef) -> NormalizedTableMeta:
        return self._metas[ref.table]


def _metas() -> list[NormalizedTableMeta]:
    return [
        NormalizedTableMeta(
            db="ods", table="t_user", comment="用户表",
            columns=[
                Column(name="id", type="bigint", is_pk=True, nullable=False, position=1),
                Column(name="name", type="varchar(64)", comment="姓名", position=2),
            ],
            primary_keys=["id"], location="s3://x/t_user",
        ),
        NormalizedTableMeta(
            db="ods", table="t_order",
            columns=[Column(name="oid", type="bigint", position=1)],
        ),
    ]


class _NoLLM:
    calls = 0

    async def __call__(self, config, messages) -> str:
        self.__class__.calls += 1
        return ""


# ── 归一 → 表 JSON ──
def test_to_table_json_is_table_shaped():
    j = to_table_json(_metas()[0])
    assert j["databaseName"] == "ods" and j["tableName"] == "t_user"
    assert j["fullTableName"] == "ods.t_user"
    assert j["columnCount"] == 2 and j["primaryKeys"] == ["id"]
    # 包成数组后应被识别为表 JSON(渲染器入口)
    assert looks_like_table_json(json.dumps([j]))


# ── 编排:建 Source + 增量去重 ──
async def test_introspect_creates_sources_and_is_incremental(repo, store, project_id):
    driver = FakeDriver(_metas())
    created = await introspect_to_sources(
        repo=repo, store=store, project_id=project_id, driver=driver
    )
    assert {s.filename for s in created} == {"ods.t_user.json", "ods.t_order.json"}
    assert all(s.scan_key in ("ods.t_user", "ods.t_order") for s in created)
    # 快照内容确实是表 JSON
    data = await store.get(created[0].object_key)
    assert looks_like_table_json(data.decode())

    # 再跑一次:内容未变 → 全部跳过(增量)
    again = await introspect_to_sources(
        repo=repo, store=store, project_id=project_id, driver=driver
    )
    assert again == []


# ── 端到端:introspect 的 Source 走完 ingest,出确定性表页 ──
async def test_introspect_source_ingests_to_table_pages(repo, store, project_id):
    driver = FakeDriver(_metas())
    created = await introspect_to_sources(
        repo=repo, store=store, project_id=project_id, driver=driver
    )
    src = next(s for s in created if s.filename == "ods.t_user.json")
    never = _NoLLM()
    result = await ingest_source(
        repo=repo, store=store, llm_config=LLMConfig(), project_id=project_id,
        source_id=src.id, llm_complete=never,
        enrich_tables=False, extract_knowledge=False,   # 纯确定性渲染,不调 LLM
    )
    assert result.page_count == 1
    page = await repo.get_page(project_id, "ods.t_user")
    assert page is not None and page.type == "entity"
    assert "`id`" in page.body and "`name`" in page.body   # 全列无损
    assert page.frontmatter.get("database") == "ods"


# ── build_dsn ──
def test_build_dsn_forms():
    assert build_dsn({"dsn": "postgresql+psycopg2://u:p@h/db"}, None) == "postgresql+psycopg2://u:p@h/db"
    assert build_dsn(
        {"engine": "postgresql", "host": "h", "port": 5432, "db": "d", "user": "u"}, "secret"
    ) == "postgresql://u:secret@h:5432/d"


# ── 连接 CRUD + introspect 触发 API ──
@pytest_asyncio.fixture
async def api_project(client) -> str:
    r = await client.post("/api/v1/projects", json={"name": "p3-proj"})
    return r.json()["id"]


async def test_connection_crud_api(client, api_project):
    base = f"/api/v1/projects/{api_project}"
    assert (await client.get(f"{base}/connections")).json() == []
    r = await client.post(
        f"{base}/connections",
        json={"provider": "db-introspect", "config": {"engine": "postgresql", "host": "h", "db": "d"},
              "secret_ref": "PG_PWD"},
    )
    assert r.status_code == 201
    cid = r.json()["id"]
    assert "secret_ref" in r.json() and "password" not in json.dumps(r.json())  # 不存明文密钥
    assert len((await client.get(f"{base}/connections")).json()) == 1
    assert (await client.delete(f"{base}/connections/{cid}")).status_code == 204
    assert (await client.get(f"{base}/connections")).json() == []
