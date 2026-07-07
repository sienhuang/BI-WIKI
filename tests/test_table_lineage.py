"""表级血缘:退化聚合、名称匹配、渲染集成(全部无需真实 DB)。"""

from __future__ import annotations

import pytest

from app.services.ingest.table_render import render_table_page
from app.services.lineage.table_lineage import TableLineageIndex, load_table_lineage_index

# 模拟从 PG 聚合查询拿到的表级边行(裸名/全名都给)
_ROWS = [
    {"src_name": "ml_ods.battleserver_battleai_end", "src_db": "ml_ods", "src_obj": "battleserver_battleai_end",
     "tgt_name": "mt_ai.battleserver_battleai_end_utc0", "tgt_db": "mt_ai", "tgt_obj": "battleserver_battleai_end_utc0",
     "field_edges": 86},
    {"src_name": "mt_dwm.dwm_x_di", "src_db": "mt_dwm", "src_obj": "dwm_x_di",
     "tgt_name": "mt_dm.dm_x_di", "tgt_db": "mt_dm", "tgt_obj": "dm_x_di", "field_edges": 434},
]


def test_index_builds_up_and_down():
    idx = TableLineageIndex.from_rows(_ROWS)
    assert bool(idx)
    # battleai_end 是源 → 它有下游,没有上游
    down = idx.downstream("battleserver_battleai_end")
    assert [e.name for e in down] == ["mt_ai.battleserver_battleai_end_utc0"]
    assert down[0].field_edges == 86
    assert idx.upstream("battleserver_battleai_end") == []
    # utc0 是目标 → 它有上游
    up = idx.upstream("battleserver_battleai_end_utc0")
    assert [e.name for e in up] == ["ml_ods.battleserver_battleai_end"]


def test_name_match_tolerates_db_suffix():
    """采集库名 ml_ods_dev 与血缘库 ml_ods 不同,但裸表名一致 → 仍能命中。"""
    idx = TableLineageIndex.from_rows(_ROWS)
    # 用 full_name=ml_ods_dev.* 查,应仍命中(按裸名)
    down = idx.downstream("battleserver_battleai_end", "ml_ods_dev.battleserver_battleai_end")
    assert len(down) == 1


def test_renderer_embeds_lineage():
    idx = TableLineageIndex.from_rows(_ROWS)
    t = {
        "databaseName": "ml_ods_dev", "tableName": "battleserver_battleai_end",
        "fullTableName": "ml_ods_dev.battleserver_battleai_end", "tableType": "external_table",
        "columnCount": 1, "columns": [{"name": "roleid", "type": "bigint", "position": 1}],
        "metadata": {"guid": "g", "location": "s3a://x"},
    }
    page = render_table_page(t, "demo.md", lineage=idx)
    body = page.body
    assert "[[mt_ai.battleserver_battleai_end_utc0]]" in body
    assert "字段级边 86" in body
    assert "下游(1)" in body and "上游(0)" in body


def test_renderer_placeholder_without_lineage():
    t = {
        "databaseName": "ml_ods_dev", "tableName": "no_lineage_tbl",
        "fullTableName": "ml_ods_dev.no_lineage_tbl",
        "columnCount": 1, "columns": [{"name": "a", "type": "string", "position": 1}],
        "metadata": {},
    }
    # 无血缘索引 / 空索引 → 提示「未加载」(区别于「确实没血缘」)
    assert "血缘库未加载" in render_table_page(t, "demo.md").body
    assert "血缘库未加载" in render_table_page(t, "demo.md", lineage=TableLineageIndex()).body
    # 有非空索引但查不到本表 → 提示「已加载但未找到本表」
    idx = TableLineageIndex.from_rows(_ROWS)
    assert "未找到本表的上下游" in render_table_page(t, "demo.md", lineage=idx).body


@pytest.mark.asyncio
async def test_load_index_no_dsn_is_empty(monkeypatch):
    """未配置血缘库 → 空索引,绝不抛。"""
    monkeypatch.setattr(
        "app.services.lineage.table_lineage.build_lineage_dsn", lambda: None
    )
    idx = await load_table_lineage_index()
    assert not bool(idx)


@pytest.mark.asyncio
async def test_load_index_bad_dsn_is_graceful():
    """配了但连不上(坏 DSN)→ 同样降级为空索引,绝不抛。"""
    idx = await load_table_lineage_index(
        dsn="postgresql://nouser:nopwd@127.0.0.1:5999/nope", schema="lineage"
    )
    assert not bool(idx)


def test_from_rows_filters_junk():
    """空名 / 空裸键的脏边被过滤掉。"""
    rows = [
        {"src_name": "", "tgt_name": "mt_dim.x", "field_edges": 1},          # 空源名
        {"src_name": "a.b", "tgt_name": "", "field_edges": 1},               # 空目标名
        {"src_name": "ml_ods.real", "src_obj": "real",
         "tgt_name": "mt_dwd.tgt", "tgt_obj": "tgt", "field_edges": 5},      # 正常
    ]
    idx = TableLineageIndex.from_rows(rows)
    assert idx.downstream("real")[0].name == "mt_dwd.tgt"
    assert "" not in idx.up and "" not in idx.down
