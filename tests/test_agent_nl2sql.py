"""BI 分析 agent M0:validate_sql 纯校验 + suggest_sql 固定链路集成。"""

from __future__ import annotations

from app.config import get_settings
from app.domain.models import Page
from app.services.agent.nl2sql import validate_sql
from app.services.agent.orchestrator import suggest_sql
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import config_from_settings


# ── validate_sql 纯函数 ──
def test_validate_ok_readonly_known_table_with_limit():
    v = validate_sql("SELECT dt, count(1) FROM ml_ods.login GROUP BY dt LIMIT 100",
                     {"ml_ods.login"})
    assert v.read_only and v.has_limit and v.unknown_tables == [] and v.ok


def test_validate_rejects_write():
    v = validate_sql("DELETE FROM ml_ods.login WHERE dt='2026-07-01'", {"ml_ods.login"})
    assert v.read_only is False and v.ok is False


def test_validate_flags_unknown_table():
    v = validate_sql("SELECT * FROM ml_ods.ghost LIMIT 10", {"ml_ods.login"})
    assert v.unknown_tables == ["ml_ods.ghost"] and v.ok is False


def test_validate_cte_not_flagged_as_unknown():
    sql = "WITH d AS (SELECT dt FROM ml_ods.login) SELECT * FROM d LIMIT 10"
    v = validate_sql(sql, {"ml_ods.login"})
    assert v.unknown_tables == [] and v.ok      # d 是 CTE,不算未知表


def test_validate_missing_limit_is_note_not_fail():
    v = validate_sql("SELECT count(1) FROM ml_ods.login", {"ml_ods.login"})
    assert v.ok and v.has_limit is False and any("LIMIT" in n for n in v.notes)


def test_validate_column_name_with_write_word_not_false_positive():
    # update_time / created_at 含 "update"/"create" 但有下划线续接,不应误判为写操作
    v = validate_sql("SELECT update_time, created_at FROM ml_ods.login LIMIT 5",
                     {"ml_ods.login"})
    assert v.read_only and v.ok


# ── suggest_sql 固定链路集成(真实 SQLite repo + fake LLM)──
async def _seed_entity(repo, project_id, slug, columns):
    sm = {
        "grain": ["dt"], "time_column": "dt",
        "columns": [{"name": c, "role": "dimension", "biz": c} for c in columns],
    }
    await repo.upsert_page(Page(
        project_id=project_id, slug=slug, type="entity", title=slug,
        body="登录明细表", frontmatter={"semantic_model": sm},
    ))


async def test_suggest_sql_grounds_and_validates(repo, vectors, embedder, project_id):
    await _seed_entity(repo, project_id, "ml_ods.login", ["dt", "uid", "game"])

    async def fake_llm(config, messages):
        # 生成引用已知表的合法只读 SQL
        return '{"sql":"SELECT dt, count(distinct uid) FROM ml_ods.login GROUP BY dt LIMIT 100","explanation":"按天算登录去重用户"}'

    res = await suggest_sql(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=fake_llm, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id,
        question="每天有多少人登录 ml_ods.login", max_tables=5, row_limit=100,
    )
    assert res.grounded is True
    assert any(t["slug"] == "ml_ods.login" for t in res.tables)
    assert res.validation["ok"] is True and res.validation["read_only"] is True
    assert "ml_ods.login" in res.sql


async def test_suggest_sql_no_tables_returns_not_grounded(repo, vectors, embedder, project_id):
    async def fake_llm(config, messages):
        return '{"sql":"SELECT 1","explanation":"x"}'

    res = await suggest_sql(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=fake_llm, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id,
        question="完全不相干的问题 zzz", max_tables=5, row_limit=100,
    )
    assert res.grounded is False and res.sql == ""


async def test_suggest_sql_flags_hallucinated_table(repo, vectors, embedder, project_id):
    await _seed_entity(repo, project_id, "ml_ods.login", ["dt", "uid"])

    async def fake_llm(config, messages):
        # LLM 引用了未接地的表 → 校验应标未知表、ok=False
        return '{"sql":"SELECT * FROM ml_ods.ghost LIMIT 10","explanation":"用了不存在的表"}'

    res = await suggest_sql(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=fake_llm, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id,
        question="登录 ml_ods.login 的情况", max_tables=5, row_limit=100,
    )
    assert res.grounded is True
    assert res.validation["ok"] is False
    assert "ml_ods.ghost" in res.validation["unknown_tables"]


# ── M1:接执行 + 解释(fake executor,不碰真实数仓)──
def _sql_then_answer(sql: str, answer: str):
    """脚本化 LLM:第1次调用(generate_sql)出 SQL,之后(interpret)出回答。"""
    n = {"i": 0}

    async def fake(config, messages):
        n["i"] += 1
        return f'{{"sql":"{sql}","explanation":"e"}}' if n["i"] == 1 else answer
    return fake


async def test_suggest_sql_no_executor_stays_m0(repo, vectors, embedder, project_id):
    """不传 executor:纯 M0,execution 空、answer 空(即便开了执行开关也不跑)。"""
    await _seed_entity(repo, project_id, "ml_ods.login", ["dt", "uid"])
    res = await suggest_sql(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=_sql_then_answer("SELECT dt FROM ml_ods.login LIMIT 10", "不该被调用"),
        llm_config=config_from_settings(), prompts=PromptRegistry(repo), project_id=project_id,
        question="每天多少人登录 ml_ods.login", max_tables=5, row_limit=100,
    )
    assert res.execution == {} and res.answer == ""


async def test_suggest_sql_executes_and_interprets(repo, vectors, embedder, project_id, monkeypatch):
    """开执行开关 + 传 fake executor:执行成功 → 基于真实返回数字给出 answer。"""
    monkeypatch.setattr(get_settings(), "agent_execute_enabled", True, raising=False)
    await _seed_entity(repo, project_id, "ml_ods.login", ["dt", "uid"])

    async def fake_exec(sql, engine, timeout_s):
        return ["dt", "cnt"], [["2026-07-01", 120], ["2026-07-02", 135]]

    res = await suggest_sql(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=_sql_then_answer(
            "SELECT dt, count(distinct uid) cnt FROM ml_ods.login GROUP BY dt LIMIT 100",
            "7-01 有 120 人,7-02 有 135 人登录。"),
        llm_config=config_from_settings(), prompts=PromptRegistry(repo), project_id=project_id,
        question="每天多少人登录 ml_ods.login", max_tables=5, row_limit=100,
        executor=fake_exec,
    )
    assert res.execution["ok"] is True and res.execution["row_count"] == 2
    assert res.answer and "120" in res.answer
