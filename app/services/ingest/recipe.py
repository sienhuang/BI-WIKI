"""Recipe —— 配置化流程(数据,不是代码)。

一个 recipe = 有序 step 列表 + 每步局部 cfg。框架先行阶段先用代码内置常量;
P1+P2 后端会再叠加 DB 覆盖(pipeline_recipe 表),解析优先级:项目 active → 全局默认 → 这里的内置常量。

平移说明(与今天行为一致):
- 旧 ingest_source 的「shared 写入循环 + dedup」内聚在单个 `persist` step,故两条 recipe 都以
  `persist`→`reviews` 收尾;后续再按需把 persist 拆成 dedup/persist/edges/index。
- 两条 recipe 共享前缀 [extract, classify];classify 写 ctx.route 后由驱动器切到对应 recipe。
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Recipe:
    name: str
    steps: list[dict]   # 有序;每项形如 {"use": "<step name>", **cfg}


DEFAULT_RECIPES: dict[str, Recipe] = {
    "document": Recipe(
        name="document",
        steps=[
            {"use": "extract"},
            {"use": "classify"},
            {"use": "analyze"},
            {"use": "generate"},
            {"use": "parse"},
            {"use": "persist"},
            {"use": "reviews"},
        ],
    ),
    "table-json": Recipe(
        name="table-json",
        steps=[
            {"use": "extract"},
            {"use": "classify"},
            {"use": "render_tables"},
            {"use": "enrich"},
            {"use": "knowledge"},
            {"use": "persist"},
            {"use": "reviews"},
        ],
    ),
    "chart-json": Recipe(
        name="chart-json",
        steps=[
            {"use": "extract"},
            {"use": "classify"},
            {"use": "render_metrics"},   # chart-index → 指标页(确定性,不走 LLM)
            {"use": "persist"},
            {"use": "reviews"},
        ],
    ),
}

# classify 不决/初次进入时的默认起点;document 路本就以 extract+classify 开头,
# 故用它作初始 recipe:table 源会在 classify 后被切到 table-json。
DEFAULT_ROUTE = "document"


def resolve_recipe(name: str) -> Recipe:
    """据 recipe 名取配置。框架先行阶段只查内置常量(DB 覆盖留待 P1+P2)。"""
    try:
        return DEFAULT_RECIPES[name]
    except KeyError:
        raise KeyError(f"未知 recipe: {name!r}(已内置:{sorted(DEFAULT_RECIPES)})")
