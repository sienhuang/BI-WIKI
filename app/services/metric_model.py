"""指标语义模型(Metric Model)工具:把结构化 metric_model 渲染成 body 段并幂等写回。

LLM 产出结构化 metric_model(dict);body 的「## 指标模型(分析/NL2SQL)」段由这里确定性渲染
(可检索、引导分析)。BEGIN/END 标记包裹,幂等替换;re-ingest 时 persist 从 carry-forward 重渲染。
见 docs/metric-semantic-model-design.md。复用 semantic_model.parse_semantic_model 解析 LLM JSON。
"""

from __future__ import annotations

from app.services.semantic_model import parse_semantic_model as parse_metric_model  # noqa: F401

_BEGIN = "<!-- BEGIN metric-model -->"
_END = "<!-- END metric-model -->"


def _li(items, fmt) -> list[str]:
    return [fmt(x) for x in (items or [])]


def render_metric_model_section(mm: dict) -> str:
    out: list[str] = ["## 指标模型(分析 / NL2SQL)", ""]

    if mm.get("aliases"):
        out += ["**别名**:" + "、".join(map(str, mm["aliases"])), ""]
    defn = mm.get("definition") or ""
    unit = mm.get("unit") or ""
    if defn or unit:
        out += [f"**业务口径**:{defn}" + (f"(单位 {unit})" if unit else ""), ""]
    if mm.get("sql_expr"):
        out += [f"**计算**:`{mm['sql_expr']}`", ""]
    g = mm.get("grain") or {}
    meta = []
    if mm.get("dataset"):
        meta.append(f"数据集 {mm['dataset']}")
    if mm.get("tables"):
        meta.append("表 " + ", ".join(map(str, mm["tables"])))
    if g.get("time_column"):
        meta.append(f"时间 {g['time_column']}({g.get('time_grain', '?')})")
    if meta:
        out += ["**" + " | ".join(meta) + "**", ""]

    if mm.get("dimensions"):
        out.append("## 可分析维度(能按什么拆)")
        out += _li(mm["dimensions"], lambda d: (
            f"- {d.get('name', '')} `{d.get('col', '')}`"
            + ("(必选)" if d.get("required") else "")
            + (f" 取值 {', '.join(map(str, d['values']))}" if d.get("values") else "")
        ))
        out.append("")
    if mm.get("required_filters"):
        out.append("## 必带条件")
        out += _li(mm["required_filters"], lambda f: f"- `{f.get('col', '')}` {f.get('note', '')}".rstrip())
        out.append("")
    if mm.get("related"):
        out.append("## 相关指标(分析时常一起看)")
        out += _li(mm["related"], lambda r: f"- {r}")
        out.append("")
    if mm.get("analysis_questions"):
        out.append("## 引导分析")
        out += _li(mm["analysis_questions"], lambda q: f"- {q}")
        out.append("")
    if mm.get("example_sql"):
        out += ["## 示例 SQL", "```sql", str(mm["example_sql"]).strip(), "```", ""]

    return "\n".join(out).rstrip()


def strip_metric_model(body: str) -> str:
    b = body or ""
    i, j = b.find(_BEGIN), b.find(_END)
    if i >= 0 and j > i:
        return (b[:i] + b[j + len(_END):]).rstrip()
    return b


def apply_metric_model(body: str, mm: dict | None) -> str:
    base = strip_metric_model(body)
    if not mm:
        return base
    block = f"{_BEGIN}\n{render_metric_model_section(mm)}\n{_END}"
    return (base.rstrip() + "\n\n" + block).strip()
