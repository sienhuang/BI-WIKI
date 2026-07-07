"""指标渲染器:把 chart-index(图表/指标定义 JSON)确定性地渲染成「指标页」。

与 table_render 同构:零幻觉、无 LLM、一指标一页。输入是前端 chart-index.generated.json
(或其分片)里的 entries —— 每条是一个图表/指标定义,带业务口径(hint)、SQL 口径(measures.col)、
维度过滤(filters)、作用域(scope/游戏)、分类(category)、数据集(dataSetId)与来源(file:line)。

按 (scope, key) 聚合:同一指标的不同 view(table/period/indicator)合并为一页,
汇总它用到的 measures / filters / view / 数据集 / 来源。产出可检索、可喂 NL2SQL 的指标页。
"""

from __future__ import annotations

import json
import re

from app.services.ingest.parser import ParsedFile

_REF = re.compile(r"<ref:([^>]+)>")


def _deref(x):
    """把序列化的 JS 引用 <ref:Operator.BETWEEN> / <ref:appname> 还原成可读文字。"""
    if isinstance(x, str):
        m = _REF.fullmatch(x.strip())
        if m:
            return m.group(1).split(".")[-1]   # Operator.BETWEEN → BETWEEN
        return x
    if isinstance(x, list):
        return [_deref(i) for i in x]
    return x


def _as_text(x) -> str:
    """把可能是 str / dict / list / ref 的值转成可读字符串。"""
    if x is None:
        return ""
    if isinstance(x, str):
        m = _REF.fullmatch(x.strip())
        return m.group(1).split(".")[-1] if m else x.strip()
    if isinstance(x, (dict, list)):
        return json.dumps(_deref(x), ensure_ascii=False)
    return str(x)


def _slugify(s: str) -> str:
    s = (s or "").strip().lower()
    s = re.sub(r"[^\w.\-]+", "-", s, flags=re.UNICODE).strip("-")
    return s or "x"


_GENERIC_ALIAS = {"num", "val", "value", "0", "1", "", "none"}


def _call_base(d: dict) -> tuple[str, str]:
    """metric_cal 形 {__call__, args:[x]} → (基列 x, 函数名)。"""
    args = d.get("args") or []
    base = "/".join(_as_text(a) for a in args) if args else _as_text(d.get("__call__"))
    return base, _as_text(d.get("__call__"))


def _measure_norm(m) -> dict:
    """把一个 measure 归一成 {col, alias, function}。

    兼容:纯字符串 col / 顶层 {__call__,args} / 普通 {col,alias} / col 内嵌 {__call__,args}。
    """
    if isinstance(m, str):
        return {"col": m, "alias": "", "function": ""}
    if not isinstance(m, dict):
        return {"col": _as_text(m), "alias": "", "function": ""}
    if "__call__" in m:                       # 顶层就是 metric_cal
        base, fn = _call_base(m)
        args = m.get("args") or []
        return {"col": base, "alias": _as_text(args[0]) if args else "", "function": fn}
    col_raw = m.get("col")
    if isinstance(col_raw, dict) and "__call__" in col_raw:   # col 内嵌 metric_cal
        base, fn = _call_base(col_raw)
        return {"col": base, "alias": _as_text(m.get("alias")) or base, "function": fn}
    return {"col": _as_text(col_raw), "alias": _as_text(m.get("alias")), "function": _as_text(m.get("function"))}


def _metric_id(scope: str, key: str, mc: dict) -> tuple:
    return (scope, key, mc["col"])


def _metric_name(entry: dict, mc: dict, n_measures: int) -> str:
    """这一 measure 对应的指标名:有意义的 alias > metric_cal 基列 > (单 measure 时)卡片标题 > col。"""
    alias = (mc.get("alias") or "").strip()
    if alias and alias.lower() not in _GENERIC_ALIAS:
        return alias
    if n_measures <= 1 and entry.get("title"):
        return str(entry["title"])
    return mc.get("col") or str(entry.get("title") or entry.get("key") or "metric")


def _filter_line(f: dict) -> str:
    col = f.get("col", "")
    op = _deref(f.get("comOperator") or f.get("operator") or "")
    vals = _deref(f.get("values") or [])
    vs = ", ".join(map(str, vals)) if isinstance(vals, list) else str(vals)
    return f"- `{col}` {op} {vs}".rstrip()


def _render_metric(g: dict, slug: str, source_filename: str) -> ParsedFile:
    """渲染一个指标(= 一个 measure)。g 聚合了产出该 measure 的所有 entry。"""
    scope, key, mc, name = g["scope"], g["key"], g["mc"], g["name"]
    entries = g["entries"]
    hint = next((e.get("hint") for e in entries if (e.get("hint") or "").strip()), "")
    category = next((e.get("category") for e in entries if e.get("category")), "")
    views = sorted({e.get("view") for e in entries if e.get("view")})
    dataset_ids = sorted({str(e.get("dataSetId")) for e in entries if e.get("dataSetId")})
    filters, seen_f = [], set()
    for e in entries:
        for f in e.get("filters") or []:
            if not isinstance(f, dict):
                continue
            kf = (f.get("col"), str(f.get("operator")), str(f.get("comOperator")))
            if f.get("col") and kf not in seen_f:
                seen_f.add(kf)
                filters.append(f)
    sources = sorted({f"{e.get('file')}:{e.get('startLine')}" for e in entries if e.get("file")})

    lines = [f"**{name}**(指标 · {scope})", ""]
    lines.append("| 项 | 值 |\n| --- | --- |")
    lines.append(f"| 指标名 | {name} |")
    lines.append(f"| 卡片/图表 key | `{key}` |")
    lines.append(f"| 作用域 | {scope} |")
    lines.append(f"| 分类 | {category or '(无)'} |")
    lines.append(f"| 展示形态 | {', '.join(views) or '(无)'} |")
    lines.append(f"| 数据集 dataSetId | {', '.join(dataset_ids) or '(无)'} |")
    lines += ["", "## 业务口径", hint.strip() if hint.strip() else "(未提供)"]
    lines += ["", "## 计算口径(SQL)", (f"- `{mc['col']}`" + (f"(别名 {mc['alias']})" if mc.get("alias") else "")) if mc.get("col") else "(无)"]
    lines += ["", f"## 维度 / 过滤(共 {len(filters)} 个)"]
    lines += [_filter_line(f) for f in filters] or ["(无)"]
    lines += ["", "## 来源"]
    lines += [f"- {s}" for s in sources] or ["(无)"]

    fm = {
        "tags": ["指标", "metric", scope] + ([category] if category else []),
        "entity_kind": "metric",
        "metric_name": name,
        "chart_key": key,
        "scope": scope,
        "category": category,
        "measure": {"col": mc.get("col"), "alias": mc.get("alias"), "function": mc.get("function")},
        "views": views,
        "dataset_ids": dataset_ids,
        "filters": [
            {"col": f.get("col"), "operator": _deref(f.get("comOperator") or f.get("operator")),
             "values": _deref(f.get("values") or [])}
            for f in filters
        ],
        "source_refs": sources,
        "sources": [source_filename],
    }
    return ParsedFile(
        rel_path=f"wiki/metrics/{slug}.md", type="metric", slug=slug,
        title=f"{name}（{scope}）", body="\n".join(lines), frontmatter=fm,
    )


def render_metric_pages(text: str, source_filename: str) -> list[ParsedFile]:
    """解析 chart-index JSON → **按 measure 一指标一页**(同一 (scope,key,col) 跨 view/entry 去重)。"""
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, ValueError):
        return []
    entries = data.get("entries") if isinstance(data, dict) else (data if isinstance(data, list) else None)
    if not isinstance(entries, list):
        return []

    groups: dict[tuple, dict] = {}
    for e in entries:
        if not isinstance(e, dict):
            continue
        scope = str(e.get("scope") or "common")
        key = str(e.get("key") or e.get("title") or "")
        if not key:
            continue
        norm = [m for m in (_measure_norm(m) for m in (e.get("measures") or [])) if m["col"]]
        if not norm:   # 无 measure → 按 key 出一个"无 SQL"指标
            gid = (scope, key, "")
            g = groups.setdefault(gid, {"scope": scope, "key": key, "mc": {"col": "", "alias": ""},
                                        "name": str(e.get("title") or key), "entries": []})
            g["entries"].append(e)
            continue
        for mc in norm:
            gid = (scope, key, mc["col"])
            if gid not in groups:
                groups[gid] = {"scope": scope, "key": key, "mc": mc,
                               "name": _metric_name(e, mc, len(norm)), "entries": []}
            groups[gid]["entries"].append(e)

    # 稳定排序 + slug 去重(同 (scope,key) 下名字撞了就 -2/-3,确定性)
    pages, used = [], {}
    for gid in sorted(groups, key=lambda x: (x[0], x[1], x[2])):
        g = groups[gid]
        base = f"metric.{g['scope']}.{_slugify(g['key'])}.{_slugify(g['name'])}"
        n = used.get(base, 0) + 1
        used[base] = n
        slug = base if n == 1 else f"{base}-{n}"
        pages.append(_render_metric(g, slug, source_filename))
    return pages


def looks_like_chart_index(text: str) -> bool:
    """嗅探:是否是 chart-index(指标定义)JSON —— entries 里带 measures/scope/category 等。"""
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, ValueError):
        return False
    es = data.get("entries") if isinstance(data, dict) else (data if isinstance(data, list) else None)
    if not isinstance(es, list) or not es:
        return False
    sample = es[0] if isinstance(es[0], dict) else {}
    return "scope" in sample and ("measures" in sample or "category" in sample) and "key" in sample
