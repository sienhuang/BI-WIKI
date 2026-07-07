"""Entity 语义模型(NL2SQL)工具:把结构化 semantic_model 渲染成 body 段并幂等写回。

LLM 只产出**结构化** semantic_model(dict);body 的「## 语义模型(NL2SQL)」段由这里**确定性渲染**
(单一真相、可检索)。用 BEGIN/END 标记包住,幂等替换;re-ingest 时 persist 从 carry-forward 的
frontmatter 重渲染该段。见 docs/entity-semantic-model-design.md。
"""

from __future__ import annotations

import json
import re

_BEGIN = "<!-- BEGIN semantic-model -->"
_END = "<!-- END semantic-model -->"


def _strip_code_fence(text: str) -> str:
    """去掉 ```json … ``` markdown 围栏,返回内部内容(无围栏则原样)。"""
    s = (text or "").strip()
    if not s.startswith("```"):
        return s
    nl = s.find("\n")
    if nl != -1:
        s = s[nl + 1:]          # 去掉首行 ``` / ```json
    s = s.rstrip()
    if s.endswith("```"):
        s = s[:-3]
    return s


def _clean_jsonc(s: str) -> str:
    """字符串感知地清理「类 JSON」噪声:去掉 // 与 /* */ 注释、尾随逗号。

    提示词骨架本身带 // 注释,模型常照抄成 JSONC;json.loads 不认。这里只在
    字符串字面量**之外**动手,字符串内的 // 、, 、括号都原样保留。
    """
    out: list[str] = []
    i, n = 0, len(s)
    in_str = esc = False
    while i < n:
        ch = s[i]
        if in_str:
            out.append(ch)
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            i += 1
            continue
        if ch == '"':
            in_str = True
            out.append(ch)
        elif ch == "/" and i + 1 < n and s[i + 1] == "/":
            j = s.find("\n", i)
            if j == -1:
                break
            i = j
            continue
        elif ch == "/" and i + 1 < n and s[i + 1] == "*":
            j = s.find("*/", i + 2)
            i = (j + 2) if j != -1 else n
            continue
        elif ch == ",":
            # 尾随逗号:逗号后(跳过空白)紧跟 } 或 ] → 丢弃逗号
            k = i + 1
            while k < n and s[k].isspace():
                k += 1
            if k < n and s[k] in "}]":
                i += 1
                continue
            out.append(ch)
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def _extract_object(s: str) -> str | None:
    """从第一个 { 起按括号配对截取一个 JSON 对象(忽略字符串内括号)。

    配平即在收尾 } 处截断(丢弃后面的解释性文字);到结尾仍未配平(被截断的
    输出)则返回从 { 到结尾的子串,交给 _repair_truncated 尽力补全。
    """
    start = s.find("{")
    if start < 0:
        return None
    depth = 0
    in_str = esc = False
    for i in range(start, len(s)):
        ch = s[i]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return s[start:i + 1]
    return s[start:]   # 未配平 → 被截断


def _repair_truncated(s: str) -> str:
    """对被截断的 JSON 尽力补全:闭合未结束的字符串,去尾随逗号,按栈补 ]/}。"""
    stack: list[str] = []
    in_str = esc = False
    for ch in s:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch in "{[":
            stack.append(ch)
        elif ch in "}]" and stack:
            stack.pop()
    repaired = s + ('"' if in_str else "")
    repaired = re.sub(r",\s*$", "", repaired.rstrip())
    for opener in reversed(stack):
        repaired += "}" if opener == "{" else "]"
    return repaired


def parse_semantic_model(text: str) -> dict | None:
    """从 LLM 输出里抠出 JSON 对象作为 semantic_model;失败返回 None。

    宽容解析,依次应对常见污染:markdown 围栏、JSONC 注释、尾随逗号、对象后
    的解释性文字、以及输出被截断(尽力补全收尾)。
    """
    cleaned = _clean_jsonc(_strip_code_fence(text))
    candidate = _extract_object(cleaned)
    if not candidate:
        return None
    for attempt in (candidate, _repair_truncated(candidate)):
        try:
            obj = json.loads(attempt)
        except (json.JSONDecodeError, ValueError):
            continue
        if isinstance(obj, dict):
            return obj
    return None


def _join_aliases(a) -> str:
    return "、".join(a) if isinstance(a, list) else str(a or "")


def render_semantic_model_section(sm: dict) -> str:
    """把结构化 semantic_model 渲染成可读 + 可检索的 markdown 段。字段缺失即跳过。"""
    out: list[str] = ["## 语义模型(NL2SQL)", ""]

    if sm.get("purpose"):
        out += [f"**业务用途**:{sm['purpose']}", ""]

    grain = sm.get("grain") or []
    if grain or sm.get("grain_desc") or sm.get("refresh"):
        parts = []
        if sm.get("grain_desc"):
            parts.append(f"一行 = {sm['grain_desc']}")
        if grain:
            parts.append(f"grain: {', '.join(grain)}")
        if sm.get("refresh"):
            parts.append(f"刷新: {sm['refresh']}")
        if sm.get("time_column"):
            parts.append(f"时间列: {sm['time_column']}")
        out += [f"**粒度与刷新**:{';'.join(parts)}", ""]
    if sm.get("required_filters"):
        out += ["**必带过滤**:" + " | ".join(sm["required_filters"]), ""]

    cols = sm.get("columns") or []
    if cols:
        out.append("**列语义**:")
        for c in cols:
            seg = f"- `{c.get('name','')}` | {c.get('role','')} | {c.get('biz','')}"
            if c.get("aliases"):
                seg += f"(别名:{_join_aliases(c['aliases'])})"
            if c.get("examples"):
                seg += f"(取值:{_join_aliases(c['examples'])})"
            if c.get("note"):
                seg += f" —— {c['note']}"
            out.append(seg)
        out.append("")

    metrics = sm.get("metrics") or []
    if metrics:
        out.append("**指标口径**:")
        for m in metrics:
            seg = f"- {m.get('name','')} = `{m.get('expr','')}`"
            if m.get("note"):
                seg += f"({m['note']})"
            out.append(seg)
        out.append("")

    joins = sm.get("joins") or []
    if joins:
        out.append("**JOIN 关系**:")
        for j in joins:
            on = ", ".join(j.get("on") or [])
            seg = f"- {on} → [[{j.get('table','')}]]"
            if j.get("note"):
                seg += f"({j['note']})"
            out.append(seg)
        out.append("")

    eqs = sm.get("example_queries") or []
    if eqs:
        out.append("**典型问题 → SQL**:")
        for e in eqs:
            out.append(f"- Q: {e.get('q','')}")
            if e.get("sql"):
                out += ["  ```sql", "  " + (e["sql"] or "").strip().replace("\n", "\n  "), "  ```"]
        out.append("")

    aliases = sm.get("aliases") or {}
    if isinstance(aliases, dict) and aliases:
        out += ["**业务别名**:" + " | ".join(f"{k}={v}" for k, v in aliases.items()), ""]

    return "\n".join(out).rstrip()


def strip_semantic_model(body: str) -> str:
    """去掉已有的语义模型段(BEGIN…END 之间整块删)。"""
    b = body or ""
    i, j = b.find(_BEGIN), b.find(_END)
    if i >= 0 and j > i:
        return (b[:i] + b[j + len(_END):]).rstrip()
    return b


def apply_semantic_model(body: str, sm: dict | None) -> str:
    """把 semantic_model 幂等地写进 body 末尾(BEGIN/END 包裹);sm 空则只清除旧段。"""
    base = strip_semantic_model(body)
    if not sm:
        return base
    block = f"{_BEGIN}\n{render_semantic_model_section(sm)}\n{_END}"
    return (base.rstrip() + "\n\n" + block).strip()
