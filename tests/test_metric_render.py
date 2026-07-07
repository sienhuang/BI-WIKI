"""chart-index → 指标页 确定性渲染 + classify 路由。"""

from __future__ import annotations

import json

from app.services.ingest.metric_render import looks_like_chart_index, render_metric_pages
from app.services.ingest.steps.classify import _rule_classify


def _chart_index(entries) -> str:
    return json.dumps({"version": "1", "entries": entries}, ensure_ascii=False)


# 同一指标(同 col)不同 view → 去重成一页
_ARPPU_IND = {
    "title": "ARPPU", "key": "arppu", "scope": "mlbb", "view": "indicator", "category": "money",
    "dataSetId": "300255", "hint": "收入/付费人数",
    "measures": [{"col": "sum(pay_amt)/sum(pay_cnt)", "alias": "num"}],   # alias 泛化 → 用卡片标题 ARPPU
    "filters": [{"col": "logymd", "comOperator": "<ref:Operator.BETWEEN>", "values": ["$a$", "$b$"]}],
}
_ARPPU_PER = {**_ARPPU_IND, "view": "period"}    # 同 (scope,key,col) → 与上面去重
# 一张表卡片里多个 measure → 每个 measure 一个指标
_TABLE = {"title": "区域", "key": "active", "scope": "wegame", "view": "table", "category": "other",
          "measures": [{"__call__": "metric_cal", "args": ["active_cnt"]},
                       {"col": {"__call__": "metric_cal", "args": ["register_cnt"]}, "alias": "register_cnt"},
                       "count(distinct uid)"]}


def test_looks_like_chart_index():
    assert looks_like_chart_index(_chart_index([_ARPPU_IND]))
    assert not looks_like_chart_index('{"databaseName":"x","columns":[]}')
    assert not looks_like_chart_index("not json")


def test_classify_routes_chart_index():
    assert _rule_classify(_chart_index([_ARPPU_IND]), "chart-index.json") == ("chart-json", 1.0)


def test_render_per_measure_grain():
    pages = render_metric_pages(_chart_index([_ARPPU_IND, _ARPPU_PER, _TABLE]), "chart-index.json")
    by = {p.slug: p for p in pages}
    # ARPPU 两个 view 去重成 1 页 + 表里 3 个 measure 各 1 页 = 4 页
    assert len(pages) == 4
    assert "metric.mlbb.arppu.arppu" in by                      # alias 泛化 → 用卡片标题命名
    assert {"metric.wegame.active.active_cnt", "metric.wegame.active.register_cnt"} <= set(by)
    arppu = by["metric.mlbb.arppu.arppu"]
    assert arppu.type == "metric" and "收入/付费人数" in arppu.body
    assert "sum(pay_amt)/sum(pay_cnt)" in arppu.body
    assert "BETWEEN" in arppu.body and "indicator" in arppu.body and "period" in arppu.body  # 两 view 合并
    assert arppu.frontmatter["entity_kind"] == "metric" and arppu.frontmatter["scope"] == "mlbb"
    assert arppu.frontmatter["chart_key"] == "arppu"
    # 嵌套 metric_cal 的 col 被还原成基列、SQL 里无 __call__
    assert "__call__" not in by["metric.wegame.active.register_cnt"].body


def test_render_handles_dirty_measures():
    # 字符串 measure / 嵌套 metric_cal / 缺 hint 都不崩,且 SQL 干净
    pages = render_metric_pages(_chart_index([_TABLE]), "chart-index.json")
    assert len(pages) == 3
    assert all("__call__" not in p.body for p in pages)
    assert any("count(distinct uid)" in p.body for p in pages)


def test_render_empty_or_invalid():
    assert render_metric_pages("not json", "x.json") == []
    assert render_metric_pages('{"entries": []}', "x.json") == []


# ── 指标语义建模(LLM)──
def test_apply_metric_model_idempotent():
    from app.services.metric_model import apply_metric_model
    mm = {"name": "ARPPU", "aliases": ["人均付费"], "sql_expr": "x", "dimensions": [{"col": "country", "name": "国家"}]}
    b1 = apply_metric_model("# ARPPU", mm)
    assert "指标模型" in b1 and "人均付费" in b1 and "国家" in b1
    b2 = apply_metric_model(b1, {"name": "X", "aliases": ["新别名"]})
    assert b2.count("BEGIN metric-model") == 1 and "人均付费" not in b2 and "新别名" in b2
    assert "BEGIN metric-model" not in apply_metric_model(b1, None)


async def test_run_metric_modeling_writes_model(repo, project_id):
    from app.domain.models import Page
    from app.services.refine.agent import RefineAgent

    await repo.upsert_page(Page(
        project_id=project_id, slug="metric.mlbb.arppu.arppu", type="metric", title="ARPPU（mlbb）",
        body="**ARPPU**(指标 · mlbb)\n\n## 业务口径\n收入/付费数",
        frontmatter={"entity_kind": "metric", "metric_name": "ARPPU", "chart_key": "arppu",
                     "scope": "mlbb", "category": "money",
                     "measure": {"col": "sum(pay_amt)/sum(pay_cnt)"},
                     "dataset_ids": ["nonexistent-999"]},   # 数据集查不到 → 优雅降级
    ))
    mm_json = ('{"name":"ARPPU","aliases":["人均付费"],"definition":"收入/付费数","unit":"元",'
               '"sql_expr":"sum(pay_amt)/sum(pay_cnt)","dimensions":[{"col":"country","name":"国家"}],'
               '"required_filters":[{"col":"appname","note":"必选游戏"}],"related":["付费数"],'
               '"analysis_questions":["看哪个游戏?"],"example_sql":"SELECT ..."}')

    async def fake_llm(config, messages):
        return "好的:\n" + mm_json

    agent = RefineAgent(repo=repo, llm_complete=fake_llm, llm_config=object(), prompts=_FakePrompts())
    res = await agent.run_metric_modeling(project_id, budget_tokens=500_000)
    assert res.modeled == 1
    p = await repo.get_page(project_id, "metric.mlbb.arppu.arppu")
    assert p.frontmatter["metric_model"]["aliases"] == ["人均付费"]
    assert "指标模型" in p.body and "国家" in p.body and "看哪个游戏?" in p.body
    # 别名进了正文 → 可检索
    assert any(sp.page.slug == "metric.mlbb.arppu.arppu"
               for sp in await repo.keyword_search(project_id, "人均付费", limit=10))


class _FakePrompts:
    async def render(self, project_id, key, vars, category="pipeline"):
        return "你是指标建模专家。"
