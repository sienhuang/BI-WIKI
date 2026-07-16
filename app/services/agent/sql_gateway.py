"""M1 只读执行网关:把 OneSQL 包成 agent 的 run_sql 工具,护栏焊死在这一层。

执行 SQL 是比"答知识库"高一个量级的风险(跑错数、烧算力、误导决策),所以本模块的立场是
**默认什么都不跑**,要跑也只跑通过静态校验的只读 SQL,且强制 LIMIT + 超时 + 行数截断。见
docs/bi-agent-design.md §5。

护栏顺序(execute_sql 内,任一不过即拒绝执行):
  ① 总开关 agent_execute_enabled 关 → 直接拒绝(默认关);
  ② validate_sql 必须 ok(只读 + 引用表都在白名单)——防幻觉 schema 的硬闸复用 M0 那套;
  ③ 无 LIMIT 则强制注入 row_limit;
  ④ 经可注入的 executor 执行,asyncio 超时兜底;
  ⑤ 行数截断到 row_limit,标记 truncated。

executor 可注入(仿 llm_complete 的做法):单测传 fake 不碰真实数仓;默认 mtbi_cli_executor
走 `mtbi-cli onesql` 子进程。真实协议为 stdout 输出 JSON 对象数组、stderr 输出 queryId/错误。
"""

from __future__ import annotations

import asyncio
import json
import logging
import re
import time
from dataclasses import dataclass, field
from typing import Awaitable, Callable

from opentelemetry import trace

from app.config import get_settings
from app.infra.otel import traced
from app.services.agent.nl2sql import validate_sql

logger = logging.getLogger("biwiki.agent")

@dataclass
class SqlExecutorResult:
    """执行器原始结果；query_id 用于审计、续接和排障。"""

    columns: list[str] = field(default_factory=list)
    rows: list[list] = field(default_factory=list)
    query_id: str = ""


class MtbiCliError(RuntimeError):
    """mtbi-cli 非零退出；保留服务端 queryId 供上层审计。"""

    def __init__(self, message: str, *, query_id: str = ""):
        super().__init__(message)
        self.query_id = query_id


# fake executor 可继续返回旧二元组；真实 mtbi executor 返回带 query_id 的结构。
SqlExecutorOutput = tuple[list[str], list[list]] | SqlExecutorResult
SqlExecutor = Callable[[str, str, int], Awaitable[SqlExecutorOutput]]

# executor 自身应按 timeout_s 自限;这是外层 backstop 的额外宽限,给 CLI 先自己超时的余地。
_TIMEOUT_GRACE_S = 5

_TRAILING_SEMI = re.compile(r";\s*$")
_QUERY_ID_LINE = re.compile(r"(?m)^queryId:\s*([A-Za-z0-9_-]+)\s*$")


@dataclass
class QueryResult:
    ok: bool = False
    columns: list[str] = field(default_factory=list)
    rows: list[list] = field(default_factory=list)   # 已按 row_limit 截断
    row_count: int = 0                                # 截断后行数
    truncated: bool = False                           # 是否因超行数被截断
    engine: str = ""
    query_id: str = ""                                 # OneSQL queryId(审计/续接/取消)
    executed_sql: str = ""                            # 实际执行的 SQL(可能被注入 LIMIT)
    elapsed_s: float = 0.0
    error: str = ""                                   # 非空即失败(被拒绝/报错/超时)

    def as_dict(self) -> dict:
        return {
            "ok": self.ok, "columns": self.columns, "rows": self.rows,
            "row_count": self.row_count, "truncated": self.truncated,
            "engine": self.engine, "query_id": self.query_id,
            "executed_sql": self.executed_sql,
            "elapsed_s": round(self.elapsed_s, 3), "error": self.error,
        }


def _inject_limit(sql: str, row_limit: int) -> str:
    """无 LIMIT 则追加。去掉行尾分号再拼(避免 `...; LIMIT n` 语法错)。"""
    s = _TRAILING_SEMI.sub("", sql.strip())
    return f"{s} LIMIT {row_limit}"


@traced("agent.execute_sql")
async def execute_sql(
    *,
    sql: str,
    allowed_tables: set[str],
    executor: SqlExecutor,
    row_limit: int | None = None,
    timeout_s: int | None = None,
    engine: str | None = None,
) -> QueryResult:
    """护栏化只读执行。任何一道护栏不过 → 返回带 error 的 QueryResult,绝不执行。"""
    span = trace.get_current_span()
    s = get_settings()
    row_limit = s.agent_sql_row_limit if row_limit is None else row_limit
    timeout_s = s.agent_sql_timeout_s if timeout_s is None else timeout_s
    engine = engine or s.agent_sql_engine

    # ① 总开关
    if not s.agent_execute_enabled:
        return QueryResult(error="执行未开启(agent_execute_enabled=False),仅生成不执行")

    # ② 静态校验:只读 + 表白名单(复用 M0 的 validate_sql)
    v = validate_sql(sql, allowed_tables)
    if not v.ok:
        span.set_attribute("agent.exec.rejected", True)
        return QueryResult(error="SQL 未过静态校验,拒绝执行:" + "；".join(v.notes))

    # ③ 强制 LIMIT
    executed = sql if v.has_limit else _inject_limit(sql, row_limit)
    span.set_attribute("agent.exec.engine", engine)
    span.set_attribute("agent.exec.limit_injected", not v.has_limit)

    # ④ 执行 + 超时兜底
    t0 = time.monotonic()
    try:
        raw_result = await asyncio.wait_for(
            executor(executed, engine, timeout_s), timeout=timeout_s + _TIMEOUT_GRACE_S
        )
    except asyncio.TimeoutError:
        logger.warning("agent.execute_sql: 超时 %ds", timeout_s)
        return QueryResult(engine=engine, executed_sql=executed,
                           elapsed_s=time.monotonic() - t0, error=f"执行超时(>{timeout_s}s)")
    except MtbiCliError as e:
        logger.warning("agent.execute_sql: OneSQL 执行失败 query_id=%s %s", e.query_id, e)
        return QueryResult(
            engine=engine, query_id=e.query_id, executed_sql=executed,
            elapsed_s=time.monotonic() - t0, error=f"执行失败:{e}",
        )
    except Exception as e:  # noqa: BLE001 — 执行后端各种报错统一兜住,不外泄堆栈
        logger.warning("agent.execute_sql: 执行失败 %s", e)
        return QueryResult(engine=engine, executed_sql=executed,
                           elapsed_s=time.monotonic() - t0, error=f"执行失败:{e}")
    elapsed = time.monotonic() - t0
    if isinstance(raw_result, SqlExecutorResult):
        columns, rows, query_id = raw_result.columns, raw_result.rows, raw_result.query_id
    else:
        columns, rows = raw_result
        query_id = ""

    # ⑤ 行数截断
    truncated = len(rows) > row_limit
    capped = rows[:row_limit]
    span.set_attribute("agent.exec.row_count", len(capped))
    span.set_attribute("agent.exec.truncated", truncated)
    logger.info("agent.execute_sql: ok rows=%d truncated=%s elapsed=%.2fs",
                len(capped), truncated, elapsed)
    return QueryResult(
        ok=True, columns=list(columns), rows=capped, row_count=len(capped),
        truncated=truncated, engine=engine, query_id=query_id,
        executed_sql=executed, elapsed_s=elapsed,
    )


def _extract_query_id(stderr: str) -> str:
    match = _QUERY_ID_LINE.search(stderr)
    return match.group(1) if match else ""


def _without_query_id(stderr: str) -> str:
    """错误正文中移除单独的 queryId 行，queryId 由结构化字段承载。"""
    return _QUERY_ID_LINE.sub("", stderr).strip()


def _parse_mtbi_json(text: str) -> tuple[list[str], list[list]]:
    """解析 mtbi-cli `--format json` 的对象数组，按首次出现顺序合并列。"""
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as e:
        raise MtbiCliError(f"mtbi-cli 返回了非 JSON 结果:{e.msg}") from e
    if not isinstance(payload, list):
        raise MtbiCliError("mtbi-cli JSON 结果不是数组")
    if not payload:
        return [], []
    if not all(isinstance(row, dict) for row in payload):
        raise MtbiCliError("mtbi-cli JSON 行不是对象")

    columns: list[str] = []
    for row in payload:
        for key in row:
            name = str(key)
            if name not in columns:
                columns.append(name)
    rows = [[row.get(column) for column in columns] for row in payload]
    return columns, rows


async def mtbi_cli_executor(sql: str, engine: str, timeout_s: int) -> SqlExecutorResult:
    """默认执行器:子进程调 `mtbi-cli onesql <sql> --engine <engine>`(仿 llm CliProvider)。

    已按 2026-07-14 实测协议实现:
      - stdout:`[{"column":"value",...}, ...]`;
      - stderr 成功时:`queryId: <id>`，失败时再跟 `错误：...`;
      - 非零退出码抛 MtbiCliError，并结构化保留 queryId。
    同时把 timeout_s 传给 CLI 的本地/远端超时；外层取消时回收子进程。
    """
    cli_timeout = max(1, int(timeout_s))
    proc = await asyncio.create_subprocess_exec(
        "mtbi-cli", "onesql", sql, "--engine", engine,
        "--format", "json", "--no-progress",
        "--timeout", f"{cli_timeout}s", "--remote-timeout", f"{cli_timeout}s",
        stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
    )
    try:
        out, err = await proc.communicate()
    except asyncio.CancelledError:
        if proc.returncode is None:
            proc.kill()
            await proc.communicate()
        raise

    stderr = err.decode("utf-8", errors="replace").strip()
    query_id = _extract_query_id(stderr)
    if proc.returncode != 0:
        message = _without_query_id(stderr) or f"mtbi-cli 退出码 {proc.returncode}"
        raise MtbiCliError(message, query_id=query_id)
    text = out.decode("utf-8", errors="replace").strip()
    try:
        columns, rows = _parse_mtbi_json(text)
    except MtbiCliError as e:
        raise MtbiCliError(str(e), query_id=query_id) from e
    return SqlExecutorResult(columns=columns, rows=rows, query_id=query_id)
