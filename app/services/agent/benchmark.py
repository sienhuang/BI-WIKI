"""版本化 BI Agent 基准集：加载、确定性验收和聚合报告。"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Awaitable, Callable

from pydantic import BaseModel, Field

from app.services.agent.orchestrator import SqlSuggestion


class BenchmarkTable(BaseModel):
    slug: str
    semantic_model: dict


class BenchmarkCase(BaseModel):
    id: str
    question: str
    expected_tables: list[str] = Field(default_factory=list)
    required_sql_patterns: list[str] = Field(default_factory=list)
    forbidden_sql_patterns: list[str] = Field(default_factory=list)
    execute: bool = False
    gold_sql: str = ""
    expected_result: dict[str, str] | None = None
    tags: list[str] = Field(default_factory=list)


class BenchmarkSuite(BaseModel):
    suite_id: str
    version: int
    project_id: str
    description: str = ""
    tables: list[BenchmarkTable] = Field(default_factory=list)
    cases: list[BenchmarkCase] = Field(default_factory=list)


class BenchmarkCaseResult(BaseModel):
    case_id: str
    passed: bool
    checks: dict[str, bool]
    grounded_tables: list[str] = Field(default_factory=list)
    sql: str = ""
    error: str = ""
    execution: dict = Field(default_factory=dict)


class BenchmarkReport(BaseModel):
    suite_id: str
    version: int
    case_count: int
    passed_count: int
    pass_rate: float
    check_rates: dict[str, float]
    results: list[BenchmarkCaseResult]


def load_suite(path: str | Path) -> BenchmarkSuite:
    return BenchmarkSuite.model_validate_json(Path(path).read_text(encoding="utf-8"))


def _result_mapping(execution: dict) -> dict[str, str]:
    columns = [str(c) for c in (execution.get("columns") or [])]
    rows = execution.get("rows") or []
    if not rows:
        return {}
    return {column: str(value) for column, value in zip(columns, rows[0], strict=False)}


def evaluate_case(
    case: BenchmarkCase,
    suggestion: SqlSuggestion,
    *,
    require_execution: bool,
) -> BenchmarkCaseResult:
    """确定性验收：不调用裁判 LLM，避免基准自身漂移。"""
    sql = suggestion.sql or ""
    sql_lower = sql.lower()
    grounded_slugs = {str(t.get("slug", "")).lower() for t in suggestion.tables}
    expected_tables = {table.lower() for table in case.expected_tables}
    execution = suggestion.execution or {}

    checks = {
        "grounded": bool(suggestion.grounded),
        "validation_ok": bool(suggestion.validation.get("ok")),
        "table_hit": expected_tables.issubset(grounded_slugs)
        and all(table in sql_lower for table in expected_tables),
        "required_sql": all(
            re.search(pattern, sql, flags=re.IGNORECASE | re.DOTALL)
            for pattern in case.required_sql_patterns
        ),
        "forbidden_sql": not any(
            re.search(pattern, sql, flags=re.IGNORECASE | re.DOTALL)
            for pattern in case.forbidden_sql_patterns
        ),
    }
    if require_execution and case.execute:
        checks["execution_ok"] = bool(execution.get("ok"))
        if case.expected_result is not None:
            actual = _result_mapping(execution)
            checks["result_match"] = all(
                actual.get(column) == str(value)
                for column, value in case.expected_result.items()
            )

    error = "；".join(name for name, ok in checks.items() if not ok)
    return BenchmarkCaseResult(
        case_id=case.id,
        passed=all(checks.values()),
        checks=checks,
        grounded_tables=sorted(grounded_slugs),
        sql=sql,
        error=error,
        execution=execution,
    )


AskCase = Callable[[BenchmarkCase], Awaitable[SqlSuggestion]]


async def run_benchmark(
    suite: BenchmarkSuite,
    ask_case: AskCase,
    *,
    require_execution: bool,
) -> BenchmarkReport:
    results: list[BenchmarkCaseResult] = []
    for case in suite.cases:
        try:
            suggestion = await ask_case(case)
            result = evaluate_case(case, suggestion, require_execution=require_execution)
        except Exception as e:  # noqa: BLE001 - 单题失败不应中断整套基准
            result = BenchmarkCaseResult(
                case_id=case.id, passed=False, checks={}, error=f"运行失败:{e}"
            )
        results.append(result)

    names = sorted({name for result in results for name in result.checks})
    rates = {
        name: round(
            sum(1 for result in results if result.checks.get(name))
            / max(1, sum(1 for result in results if name in result.checks)),
            4,
        )
        for name in names
    }
    passed = sum(1 for result in results if result.passed)
    return BenchmarkReport(
        suite_id=suite.suite_id,
        version=suite.version,
        case_count=len(results),
        passed_count=passed,
        pass_rate=round(passed / len(results), 4) if results else 0.0,
        check_rates=rates,
        results=results,
    )


def report_json(report: BenchmarkReport) -> str:
    return json.dumps(report.model_dump(mode="json"), ensure_ascii=False, indent=2)
