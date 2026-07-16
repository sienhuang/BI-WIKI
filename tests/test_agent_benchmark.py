"""Agent benchmark 的确定性验收与聚合。"""

from __future__ import annotations

from app.services.agent.benchmark import BenchmarkCase, BenchmarkSuite, evaluate_case, run_benchmark
from app.services.agent.orchestrator import SqlSuggestion


def _case() -> BenchmarkCase:
    return BenchmarkCase(
        id="q1", question="DAU?", expected_tables=["bi_test.login"],
        required_sql_patterns=[r"count\s*\(\s*distinct", r"logymd\s*="],
        forbidden_sql_patterns=[r"select\s+\*"], execute=True,
        gold_sql="SELECT 42 AS dau",
        expected_result={"dau": "42"},
    )


def _suggestion() -> SqlSuggestion:
    return SqlSuggestion(
        question="DAU?", rewritten_query="DAU?", grounded=True,
        tables=[{"slug": "bi_test.login"}],
        sql="SELECT COUNT(DISTINCT roleid) AS dau FROM bi_test.login WHERE logymd='2024-01-01'",
        validation={"ok": True},
        execution={"ok": True, "columns": ["dau"], "rows": [["42"]]},
    )


def test_evaluate_case_checks_grounding_sql_and_result():
    result = evaluate_case(_case(), _suggestion(), require_execution=True)
    assert result.passed is True
    assert all(result.checks.values())


def test_evaluate_case_detects_wrong_result_and_forbidden_sql():
    suggestion = _suggestion()
    suggestion.sql = "SELECT * FROM bi_test.login WHERE logymd='2024-01-01'"
    suggestion.execution["rows"] = [["41"]]
    result = evaluate_case(_case(), suggestion, require_execution=True)
    assert result.passed is False
    assert result.checks["required_sql"] is False
    assert result.checks["forbidden_sql"] is False
    assert result.checks["result_match"] is False


async def test_run_benchmark_aggregates_without_llm_judge():
    suite = BenchmarkSuite(
        suite_id="s", version=1, project_id="00000000-0000-0000-0000-000000000000",
        cases=[_case(), _case().model_copy(update={"id": "q2"})],
    )

    async def ask(case):
        return _suggestion()

    report = await run_benchmark(suite, ask, require_execution=True)
    assert report.case_count == 2 and report.passed_count == 2
    assert report.pass_rate == 1.0 and report.check_rates["result_match"] == 1.0
