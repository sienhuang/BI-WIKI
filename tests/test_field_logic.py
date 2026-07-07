"""字段级链路 SQL 重建(移植自 MetaWIKI)。用 fake asyncpg 连接验证异步 DB 层 + 渲染,无需真血缘库。"""

from __future__ import annotations

import json

from app.services.lineage.field_logic import (
    FieldLogicExtractor,
    FieldMeta,
    _dataset_alias,
    _normalize_sql,
    _split_ref,
)

# 最小 JobModel:mt_ads.ads_x.active_cnt = COUNT(src.uid) GROUP BY dt,来源 mt_ods.src
_FIELD_ROWS = [
    ("f_cnt", "table.mt_ads.ads_x", "mt_ads.ads_x", "active_cnt", "e1", "stage1", "COUNT(s.uid) AS active_cnt", json.dumps(["f_uid"])),
    ("f_dt", "table.mt_ads.ads_x", "mt_ads.ads_x", "dt", "e2", "stage1", "s.dt AS dt", json.dumps(["f_sdt"])),
    ("f_uid", "table.mt_ods.src", "mt_ods.src", "uid", None, None, None, None),
    ("f_sdt", "table.mt_ods.src", "mt_ods.src", "dt", None, None, None, None),
]


class _FakeConn:
    async def fetch(self, sql, *params):
        s = sql.lower()
        if "with recursive lineage" in s:
            return [(1, "f_cnt", "active_cnt", "mt_ads.ads_x", "COUNT(s.uid) AS active_cnt",
                     "f_uid", "uid", "mt_ods.src", None, "AGGREGATED")]
        if "source_field_ids" in s:
            return _FIELD_ROWS
        if "where d.dataset_name" in s:
            return [("f_cnt", "table.mt_ads.ads_x", "mt_ads.ads_x", "active_cnt", "e1", "stage1",
                     "COUNT(s.uid) AS active_cnt", "job1")]
        if "producer_stage_id" in s:
            return [("stage1", "s1", "aggregate", 1, "table.mt_ads.ads_x", "mt_ads.ads_x")]
        if "stage_input si" in s:
            return [("stage1", 0, "table.mt_ods.src", "mt_ods.src", "table")]
        if "stage_group_by" in s:
            return [("stage1", "e2", 0, "s.dt AS dt")]
        if "stage_join" in s or "stage_predicate" in s:
            return []
        return []

    async def close(self):
        pass


def test_pure_helpers():
    assert _split_ref("mt_ads.ads_x.active_cnt") == ("mt_ads.ads_x", "active_cnt")
    assert _normalize_sql("  SUM(a)  AS  x ") == "sum(a)"
    assert _dataset_alias("mt_ads.ads_x") == "ads_x"


async def test_build_candidate_sql():
    ex = FieldLogicExtractor(_FakeConn(), "lineage")
    target = await ex.resolve_target_field("mt_ads.ads_x", "active_cnt")
    assert target["field_id"] == "f_cnt" and target["job_id"] == "job1"

    lineage, sql = await ex.build_candidate_sql(target["field_id"], target["job_id"])
    # 递归血缘
    assert lineage and lineage[0]["lineage_type"] == "AGGREGATED"
    # 重建 SQL 结构:WITH CTE + 目标投影 + GROUP BY(维度列 dt 被闭包带入)
    assert sql.startswith("WITH")
    assert "ads_x AS (" in sql
    assert "COUNT(s.uid) AS active_cnt" in sql
    assert "FROM mt_ods.src AS src" in sql
    assert "GROUP BY s.dt" in sql
    assert sql.strip().endswith("SELECT\n    ads_x.active_cnt\nFROM ads_x;")


async def test_recursive_lineage_only():
    ex = FieldLogicExtractor(_FakeConn(), "lineage")
    rows = await ex.fetch_recursive_lineage("f_cnt")
    assert rows[0]["source_dataset_name"] == "mt_ods.src"
    assert rows[0]["target_field_name"] == "active_cnt"


def test_union_placeholder_falls_back_to_field_name():
    """毛刺1:UNION_BRANCH_COLUMN[n] 占位符渲染时回退真实 field_name。"""
    ex = FieldLogicExtractor(_FakeConn(), "lineage")
    ph = FieldMeta("f", "d", "t", "channel", None, None, "UNION_BRANCH_COLUMN[3]")
    assert ex._col_expr(ph) == "channel"
    normal = FieldMeta("f", "d", "t", "cnt", "e", "s", "SUM(x) AS cnt")
    assert ex._col_expr(normal) == "SUM(x) AS cnt"
    empty = FieldMeta("f", "d", "t", "raw", None, None, None)
    assert ex._col_expr(empty) == "raw"


def test_join_alias_override():
    """毛刺2:join 条件里的原别名(t0)与被改名的 base(t_dim)不一致时,base 对齐为 t0。"""
    ex = FieldLogicExtractor(_FakeConn(), "lineage")
    # 非物理表(CTE)base:未被条件引用 + 恰好一个对不上的别名 → 补 AS
    assert ex._render_relation("ds.x.t_dim", "t_dim", "t0") == "t_dim AS t0"
    # 无 override 时保持原样
    assert ex._render_relation("ds.x.t_dim", "t_dim") == "t_dim"
    # 物理表始终 name AS alias
    assert ex._render_relation("table.a.b", "a.b") == "a.b AS b"
