"""BI 分析 agent ReAct 循环(agent 模式)单测。

用脚本化 fake LLM(每轮返回预设 JSON 动作)驱动循环,不打真网络。
注:测试不种 glossary 页,故 resolve_terms 内的 rewrite 不会调 LLM,fake 响应与循环轮次 1:1。
"""

from __future__ import annotations

import json

from app.config import get_settings
from app.domain.models import Page
from app.services.agent.loop import run_agent_loop
from app.services.agent.skills import get_skill_registry
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import config_from_settings


def _scripted(responses: list[str]):
    state = {"i": 0}

    async def fake(config, messages):
        r = responses[min(state["i"], len(responses) - 1)]
        state["i"] += 1
        return r
    return fake


def _act(action: str, **inp) -> str:
    return json.dumps({"thought": "t", "action": action, "action_input": inp}, ensure_ascii=False)


async def _seed(repo, project_id, slug="ml_ods.login", columns=("dt", "uid")):
    sm = {"grain": ["dt"], "time_column": "dt",
          "columns": [{"name": c, "role": "dimension", "biz": c} for c in columns]}
    await repo.upsert_page(Page(
        project_id=project_id, slug=slug, type="entity", title=slug,
        body="登录明细", frontmatter={"semantic_model": sm},
    ))


async def _run(repo, vectors, embedder, project_id, responses, max_steps=6,
               executor=None, max_sql_runs=3):
    return await run_agent_loop(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=_scripted(responses), llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id,
        question="每天多少人登录 ml_ods.login", max_tables=5, row_limit=100, max_steps=max_steps,
        executor=executor, max_sql_runs=max_sql_runs,
    )


async def test_loop_search_inspect_finalize(repo, vectors, embedder, project_id):
    await _seed(repo, project_id)
    res = await _run(repo, vectors, embedder, project_id, [
        _act("search_tables", query="登录"),
        _act("get_table_semantics", slug="ml_ods.login"),
        _act("finalize",
             sql="SELECT dt, count(distinct uid) FROM ml_ods.login GROUP BY dt LIMIT 100",
             explanation="按天登录去重"),
    ])
    assert res.mode == "agent" and res.grounded is True
    assert any(t["slug"] == "ml_ods.login" for t in res.tables)
    assert res.validation["ok"] is True and "ml_ods.login" in res.sql
    assert [s["action"] for s in res.steps] == ["search_tables", "get_table_semantics", "finalize"]


async def test_loop_finalize_on_uninspected_table_flagged(repo, vectors, embedder, project_id):
    """agent 没 get_table_semantics 就 finalize 用某表 → 终校验白名单里没有 → 标未知表。"""
    await _seed(repo, project_id)
    res = await _run(repo, vectors, embedder, project_id, [
        _act("search_tables", query="登录"),   # 只搜、没看语义
        _act("finalize", sql="SELECT * FROM ml_ods.login LIMIT 10", explanation="直接用"),
    ])
    assert res.validation["ok"] is False
    assert "ml_ods.login" in res.validation["unknown_tables"]


async def test_loop_self_correct_via_validate(repo, vectors, embedder, project_id):
    """agent 先 validate 到未知表,再看语义后 finalize → 最终通过。"""
    await _seed(repo, project_id)
    res = await _run(repo, vectors, embedder, project_id, [
        _act("validate_sql", sql="SELECT * FROM ml_ods.login LIMIT 10"),  # 还没看表→未知
        _act("get_table_semantics", slug="ml_ods.login"),                  # 补看语义
        _act("finalize", sql="SELECT dt FROM ml_ods.login LIMIT 10", explanation="修正后"),
    ])
    assert res.validation["ok"] is True
    # 中间那步 validate 的观察应体现"未知表"
    vstep = next(s for s in res.steps if s["action"] == "validate_sql")
    assert "ml_ods.login" in vstep["observation"]


async def test_loop_hits_max_steps_without_finalize(repo, vectors, embedder, project_id):
    await _seed(repo, project_id)
    res = await _run(repo, vectors, embedder, project_id,
                     [_act("search_tables", query="x")], max_steps=3)
    assert res.sql == "" and len(res.steps) == 3
    assert res.validation["ok"] is False
    assert res.skill == {"matched": False, "selection": "none", "reason": "disabled"}


async def test_loop_parse_error_then_recovers(repo, vectors, embedder, project_id):
    await _seed(repo, project_id)
    res = await _run(repo, vectors, embedder, project_id, [
        "这不是 JSON 随便说点啥",
        _act("finalize", sql="SELECT 1 LIMIT 1", explanation="兜底"),
    ])
    assert any(s["action"] == "(parse_error)" for s in res.steps)
    assert res.sql == "SELECT 1 LIMIT 1"


async def test_loop_loads_skill_into_prompt_and_result(repo, vectors, embedder, project_id):
    skill = get_skill_registry().get("login_activity_analysis")
    assert skill is not None
    seen = {}

    async def fake(config, messages):
        seen["system"] = messages[0].content
        return _act("finalize", sql="SELECT 1 LIMIT 1", explanation="完成")

    res = await run_agent_loop(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=fake, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id,
        question="登录 DAU", max_tables=5, row_limit=100, max_steps=2,
        skill=skill, skill_selection="login_activity_analysis",
    )
    assert "已加载分析 Skill" in seen["system"]
    assert "角色唯一键" in seen["system"]
    assert res.skill["id"] == "login_activity_analysis"
    assert res.skill["version"] == 1
    assert res.skill["matched"] is True
    assert res.skill["reason"] == "explicit"


# ── run_sql:循环内真跑 + 自纠错 + 护栏(fake executor,不碰真实数仓)──
_GOOD_SQL = "SELECT dt, count(distinct uid) cnt FROM ml_ods.login GROUP BY dt LIMIT 100"


async def test_loop_run_sql_success_interprets(repo, vectors, embedder, project_id, monkeypatch):
    monkeypatch.setattr(get_settings(), "agent_execute_enabled", True, raising=False)
    await _seed(repo, project_id)

    async def ex(sql, engine, timeout_s):
        return ["dt", "cnt"], [["2026-07-01", 120], ["2026-07-02", 135]]

    # 循环 4 次(search/get_sem/run_sql/finalize)+ 末尾 interpret 1 次 → 5 条脚本
    res = await _run(repo, vectors, embedder, project_id, [
        _act("search_tables", query="登录"),
        _act("get_table_semantics", slug="ml_ods.login"),
        _act("run_sql", sql=_GOOD_SQL),
        _act("finalize", sql=_GOOD_SQL, explanation="按天登录去重"),
        "7-01 有 120 人登录。",   # interpret_result 的回答
    ], executor=ex)
    assert res.execution.get("ok") is True and res.execution["row_count"] == 2
    assert "120" in res.answer
    assert any(s["action"] == "run_sql" and "跑通" in s["observation"] for s in res.steps)


async def test_loop_run_sql_error_then_self_corrects(repo, vectors, embedder, project_id, monkeypatch):
    """首次 run_sql 报错 → 错误回喂 → agent 改 SQL 再跑成功。"""
    monkeypatch.setattr(get_settings(), "agent_execute_enabled", True, raising=False)
    await _seed(repo, project_id)
    calls = {"n": 0}

    async def ex(sql, engine, timeout_s):
        calls["n"] += 1
        if calls["n"] == 1:
            raise RuntimeError("presto 语法错误 DATE_SUB")
        return ["dt", "cnt"], [["2026-07-01", 120]]

    res = await _run(repo, vectors, embedder, project_id, [
        _act("search_tables", query="登录"),
        _act("get_table_semantics", slug="ml_ods.login"),
        _act("run_sql", sql="SELECT dt FROM ml_ods.login WHERE dt>=DATE_SUB(CURRENT_DATE,7) LIMIT 100"),
        _act("run_sql", sql=_GOOD_SQL),   # 改对后重跑
        _act("finalize", sql=_GOOD_SQL, explanation="修正方言后"),
        "共 120 人。",
    ], executor=ex)
    run_steps = [s for s in res.steps if s["action"] == "run_sql"]
    assert len(run_steps) == 2 and "执行失败" in run_steps[0]["observation"]
    assert res.execution.get("ok") is True and "120" in res.answer


async def test_loop_run_sql_budget_capped(repo, vectors, embedder, project_id, monkeypatch):
    """max_sql_runs=1:第二次 run_sql 被拒,executor 只被调一次。"""
    monkeypatch.setattr(get_settings(), "agent_execute_enabled", True, raising=False)
    await _seed(repo, project_id)
    calls = {"n": 0}

    async def ex(sql, engine, timeout_s):
        calls["n"] += 1
        return ["dt"], [["2026-07-01"]]

    res = await _run(repo, vectors, embedder, project_id, [
        _act("search_tables", query="登录"),
        _act("get_table_semantics", slug="ml_ods.login"),
        _act("run_sql", sql=_GOOD_SQL),
        _act("run_sql", sql=_GOOD_SQL),   # 超预算,应被拒
        _act("finalize", sql=_GOOD_SQL, explanation="x"),
        "答案",
    ], executor=ex, max_sql_runs=1)
    run_steps = [s for s in res.steps if s["action"] == "run_sql"]
    assert calls["n"] == 1
    assert any("达执行上限" in s["observation"] for s in run_steps)


async def test_loop_run_sql_refused_when_execute_off(repo, vectors, embedder, project_id):
    """不传 executor(自动执行关):run_sql 被拒,不产出 answer。"""
    await _seed(repo, project_id)
    res = await _run(repo, vectors, embedder, project_id, [
        _act("search_tables", query="登录"),
        _act("get_table_semantics", slug="ml_ods.login"),
        _act("run_sql", sql=_GOOD_SQL),
        _act("finalize", sql=_GOOD_SQL, explanation="只出候选"),
    ], executor=None)
    rs = next(s for s in res.steps if s["action"] == "run_sql")
    assert "执行未开启" in rs["observation"]
    assert res.answer == "" and res.execution == {}
