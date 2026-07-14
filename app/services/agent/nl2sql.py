"""接地 NL2SQL 生成 + 静态校验(M0,不执行)。

- generate_sql:基于接地表的语义上下文让 LLM 写 SQL,输出 {sql, explanation}。
- validate_sql:纯静态检查(只读 / 表白名单 / LIMIT),**不连库、不执行**。防幻觉 schema 的第一道闸。
静态校验是"尽力而为"(正则级),M1 执行前应叠加更强校验(如 sqlglot 解析);M0 够用。
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from uuid import UUID

from app.infra.otel import traced
from app.services.agent.tools import GroundedTable, LlmComplete
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.types import ChatMessage, LLMConfig, Role

# 写操作关键词(只读护栏):出现任一即判定非只读。\b + 下划线特性使 update_time/created_at 等列名不误伤。
_WRITE_KW = re.compile(
    r"\b(insert|update|delete|drop|alter|create|truncate|merge|grant|revoke|replace|call|use|set)\b",
    re.IGNORECASE,
)
# FROM / JOIN 后面的表标识(库名.表名 或 表名);后接 "(" 的子查询不会被 [a-zA-Z_] 命中,自动跳过。
_TABLE_REF = re.compile(r"\b(?:from|join)\s+([a-zA-Z_][\w.]*)", re.IGNORECASE)
# CTE 名(WITH x AS (...), y AS (...)):这些是别名不是真表,校验时要从"未知表"里排除。
_CTE_NAME = re.compile(r"(?:\bwith\s+|,\s*)([a-zA-Z_]\w*)\s+as\s*\(", re.IGNORECASE)
_LIMIT = re.compile(r"\blimit\s+\d+", re.IGNORECASE)


def _strip_sql_comments(sql: str) -> str:
    sql = re.sub(r"--[^\n]*", " ", sql)          # 行注释
    sql = re.sub(r"/\*.*?\*/", " ", sql, flags=re.DOTALL)  # 块注释
    return sql


@dataclass
class SqlValidation:
    ok: bool = False
    read_only: bool = False
    has_limit: bool = False
    unknown_tables: list[str] = field(default_factory=list)   # 引用了但不在白名单的表(硬问题)
    notes: list[str] = field(default_factory=list)

    def as_dict(self) -> dict:
        return {
            "ok": self.ok, "read_only": self.read_only, "has_limit": self.has_limit,
            "unknown_tables": self.unknown_tables, "notes": self.notes,
        }


@traced()
def validate_sql(sql: str, allowed_tables: set[str]) -> SqlValidation:
    """静态校验:只读 + 表白名单 + LIMIT。allowed_tables 用小写比较(大小写不敏感)。"""
    v = SqlValidation()
    body = _strip_sql_comments(sql or "").strip()
    if not body:
        v.notes.append("SQL 为空")
        return v

    # 只读:必须以 SELECT / WITH 开头,且不含写操作关键词
    head = body.lstrip("( \t\n").split(None, 1)[0].lower() if body else ""
    starts_ok = head in ("select", "with")
    has_write = bool(_WRITE_KW.search(body))
    v.read_only = starts_ok and not has_write
    if not starts_ok:
        v.notes.append(f"未以 SELECT/WITH 开头(实际:{head or '空'})")
    if has_write:
        v.notes.append("检测到写操作关键词(只允许只读查询)")

    # 表白名单:引用的表须都在语义层里存在;排除 CTE 名
    ctes = {m.group(1).lower() for m in _CTE_NAME.finditer(body)}
    allowed = {t.lower() for t in allowed_tables}
    refs = {m.group(1) for m in _TABLE_REF.finditer(body)}
    unknown = sorted(r for r in refs if r.lower() not in allowed and r.lower() not in ctes)
    v.unknown_tables = unknown
    if unknown:
        v.notes.append("引用了不在语义层里的表(可能是幻觉):" + "、".join(unknown))

    # LIMIT:缺失只提示,不判失败(聚合查询未必需要)
    v.has_limit = bool(_LIMIT.search(body))
    if not v.has_limit:
        v.notes.append("未见 LIMIT,建议加上以控返回量")

    # ok:只读 且 无未知表(列级校验 M0 不做硬失败)
    v.ok = v.read_only and not v.unknown_tables
    return v


def _parse_llm(raw: str) -> tuple[str, str]:
    """解析 LLM 的 {sql, explanation}(容忍围栏/杂字)。失败则把整段当 SQL、解释留空。"""
    s = (raw or "").strip()
    s2 = re.sub(r"^```(?:json)?\s*|\s*```$", "", s, flags=re.MULTILINE).strip()
    a, b = s2.find("{"), s2.rfind("}")
    if a != -1 and b > a:
        try:
            d = json.loads(s2[a : b + 1])
            if isinstance(d, dict) and d.get("sql"):
                return str(d["sql"]).strip(), str(d.get("explanation") or "").strip()
        except (json.JSONDecodeError, ValueError):
            pass
    # 退化:抠 ```sql``` 块;再不行整段当 SQL
    m = re.search(r"```sql\s*(.+?)```", s, flags=re.DOTALL | re.IGNORECASE)
    if m:
        return m.group(1).strip(), ""
    return s, ""


def _rows_preview(columns: list[str], rows: list[list], max_rows: int = 50) -> str:
    """把结果行拍成紧凑文本喂 LLM(控 token):表头 + 前 max_rows 行。"""
    head = " | ".join(str(c) for c in columns)
    lines = [head, "-" * min(len(head), 80)]
    for r in rows[:max_rows]:
        lines.append(" | ".join("" if c is None else str(c) for c in r))
    if len(rows) > max_rows:
        lines.append(f"…(另有 {len(rows) - max_rows} 行未显示)")
    return "\n".join(lines)


@traced()
async def interpret_result(
    *,
    llm_complete: LlmComplete,
    llm_config: LLMConfig,
    prompts: PromptRegistry,
    project_id: UUID,
    question: str,
    executed_sql: str,
    columns: list[str],
    rows: list[list],
    truncated: bool,
) -> str:
    """基于**真实返回数据**回答用户问题(prompt 禁编造数字)。返回中文回答正文。"""
    sys_prompt = await prompts.render(project_id, "interpret", {}, "agent")
    user = await prompts.render(project_id, "interpret_user", {
        "question": question, "sql": executed_sql,
        "columns": ", ".join(str(c) for c in columns) or "(无)",
        "rows": _rows_preview(columns, rows) if rows else "(空结果集)",
        "truncated": truncated,
    }, "agent")
    return (await llm_complete(
        llm_config,
        [ChatMessage(role=Role.system, content=sys_prompt),
         ChatMessage(role=Role.user, content=user)],
    )).strip()


@traced()
async def generate_sql(
    *,
    llm_complete: LlmComplete,
    llm_config: LLMConfig,
    prompts: PromptRegistry,
    project_id: UUID,
    question: str,
    tables: list[GroundedTable],
    row_limit: int,
    engine: str = "PRESTO",
) -> tuple[str, str]:
    """基于接地表语义写 SQL(按目标引擎方言)。返回 (sql, explanation)。"""
    blocks = []
    for t in tables:
        blocks.append(f"### 表 `{t.slug}`（{t.title}）\n{t.semantic_md}")
    tables_ctx = "\n\n".join(blocks) if blocks else "(无)"
    sys_prompt = await prompts.render(
        project_id, "nl2sql", {"row_limit": row_limit, "engine": engine}, "agent"
    )
    user = await prompts.render(
        project_id, "nl2sql_user", {"question": question, "tables": tables_ctx}, "agent"
    )
    out = await llm_complete(
        llm_config,
        [ChatMessage(role=Role.system, content=sys_prompt),
         ChatMessage(role=Role.user, content=user)],
    )
    return _parse_llm(out)
