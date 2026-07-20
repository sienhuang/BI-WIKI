"""评估编排:run_evaluation 跑完整轮 → 逐题落库 + 聚合 avg(monkeypatch 掉检索回答)。"""

from __future__ import annotations

import app.services.eval.runner as runner_mod
from app.services.agent.orchestrator import SqlSuggestion
from app.services.eval.models import EvalItem, EvalRun
from app.services.eval.runner import _agent_metrics, run_evaluation
from app.services.eval.store import EvalStore
from app.services.llm.types import LLMConfig


def fake_judge(reply: str):
    async def _call(config, messages):
        return reply
    return _call


def test_agent_metrics_are_target_specific():
    chain_item = EvalItem(
        project_id="00000000-0000-0000-0000-000000000001",
        question="Q", target="agent_chain", agent_execute=True,
        expected_slugs=["bi_test.login"],
        criteria={
            "required_sql_terms": ["roleid", "zoneid"],
            "expected_result": {"dau": "100"},
        },
    )
    chain = SqlSuggestion(
        question="Q", rewritten_query="", grounded=True,
        tables=[{"slug": "bi_test.login"}],
        sql="SELECT COUNT(DISTINCT roleid) AS dau FROM bi_test.login LIMIT 1000",
        validation={"ok": True},
        execution={"ok": True, "columns": ["dau"], "rows": [["99"]]},
    )
    chain_metrics = _agent_metrics(chain_item, chain, max_steps=6)
    assert chain_metrics["checks"]["table_hit"] is True
    assert chain_metrics["checks"]["required_sql"] is False
    assert chain_metrics["checks"]["execution_ok"] is True
    assert chain_metrics["checks"]["result_match"] is False

    loop_item = chain_item.model_copy(update={
        "target": "agent_loop",
        "criteria": {
            "expected_actions": ["run_sql", "finalize"],
            "require_correction": True,
            "expected_skill": "login_activity_analysis",
        },
    })
    loop = SqlSuggestion(
        question="Q", rewritten_query="", grounded=True,
        tables=[{"slug": "bi_test.login"}], sql="SELECT 1 LIMIT 1",
        validation={"ok": True}, execution={"ok": True}, mode="agent",
        skill={"id": "login_activity_analysis", "version": 1},
        steps=[
            {"step": 1, "action": "run_sql", "observation": "执行失败:语法错误"},
            {"step": 2, "action": "run_sql", "observation": "跑通 1 行"},
            {"step": 3, "action": "finalize", "observation": "(finalize)"},
        ],
    )
    loop_metrics = _agent_metrics(loop_item, loop, max_steps=6)
    assert loop_metrics["checks"]["expected_actions"] is True
    assert loop_metrics["checks"]["self_correction"] is True
    assert loop_metrics["checks"]["within_step_budget"] is True
    assert loop_metrics["checks"]["skill_match"] is True


async def test_run_evaluation_recall_glob_and_nl(session_factory, project_id, monkeypatch):
    """召回判定:精确/通配符命中、未命中、无标准(None)、自然语言(LLM)。"""
    store = EvalStore(session_factory)
    exact = await store.create_item(EvalItem(project_id=project_id, question="Qe", expected_slugs=["db.x"]))
    glob = await store.create_item(EvalItem(project_id=project_id, question="Qg", expected_slugs=["db.*"]))
    miss = await store.create_item(EvalItem(project_id=project_id, question="Qm", expected_slugs=["other.*"]))
    none = await store.create_item(EvalItem(project_id=project_id, question="Qn"))  # 无标准 → 不计
    nl = await store.create_item(EvalItem(project_id=project_id, question="Ql", recall_goal="包含英雄信息的表"))

    async def fake_answer(**kwargs):
        return "ans", [{"slug": "db.x", "title": "英雄表", "type": "entity", "score": 1.0}]

    monkeypatch.setattr(runner_mod, "answer_once", fake_answer)
    run = EvalRun(project_id=project_id, status="pending", item_count=5)
    await store.create_run(run)

    # llm_complete 同时被裁判(score)和召回 NL 判定(recall)调用 → 按内容分流
    async def fake_llm(config, messages):
        sys = messages[0].content
        return '{"recall": true, "reason": "命中"}' if "召回" in sys else '{"score": 90, "reason": "ok"}'

    await run_evaluation(
        store=store, repo=None, vectors=None, embedder=None,
        llm_config=LLMConfig(), project_id=project_id, run_id=run.id,
        items=[exact, glob, miss, none, nl], llm_complete=fake_llm,
    )

    by_q = {r.question: r.recall_hit for r in await store.list_results(run.id)}
    assert by_q == {"Qe": True, "Qg": True, "Qm": False, "Qn": None, "Ql": True}
    saved = await store.get_run(project_id, run.id)
    assert saved.recall_rate == 0.75  # 命中 3 / 有标准 4(Qn 不计)


async def test_run_evaluation_scores_and_aggregates(session_factory, project_id, monkeypatch):
    store = EvalStore(session_factory)
    # 两道题(一道带参考答案)
    i1 = await store.create_item(EvalItem(project_id=project_id, question="Q1", reference_answer="R1"))
    i2 = await store.create_item(EvalItem(project_id=project_id, question="Q2"))

    # 绕开真实检索:answer_once 直接返回固定回答 + 引用
    async def fake_answer(**kwargs):
        return f"回答-{kwargs['query']}", [{"slug": "x", "title": "X", "type": "entity", "score": 1.0}]

    monkeypatch.setattr(runner_mod, "answer_once", fake_answer)

    run = EvalRun(project_id=project_id, status="pending", item_count=2)
    await store.create_run(run)

    avg = await run_evaluation(
        store=store, repo=None, vectors=None, embedder=None,
        llm_config=LLMConfig(), project_id=project_id, run_id=run.id,
        items=[i1, i2], llm_complete=fake_judge('{"score": 80, "reason": "ok"}'),
    )

    assert avg == 80.0
    saved = await store.get_run(project_id, run.id)
    assert saved.status == "done" and saved.avg_score == 80.0 and saved.item_count == 2

    results = await store.list_results(run.id)
    assert len(results) == 2
    assert all(r.score == 80.0 for r in results)
    assert results[0].answer.startswith("回答-")
    assert results[0].refs and results[0].refs[0]["slug"] == "x"


async def test_run_evaluation_folder_breakdown(session_factory, project_id, monkeypatch):
    store = EvalStore(session_factory)
    f1 = await store.create_folder(project_id, "血缘")
    f2 = await store.create_folder(project_id, "字段含义")
    await store.create_item(EvalItem(project_id=project_id, question="QA", folder_id=f1.id))
    await store.create_item(EvalItem(project_id=project_id, question="QB", folder_id=f2.id))
    # 经 list_items 取回(folder_name 已回填),与生产中 runner 一致
    items = await store.list_items(project_id, only_enabled=True)

    async def fake_answer(**kwargs):
        return "ans", []

    monkeypatch.setattr(runner_mod, "answer_once", fake_answer)
    run = EvalRun(project_id=project_id, status="pending", item_count=2)
    await store.create_run(run)
    await run_evaluation(
        store=store, repo=None, vectors=None, embedder=None, llm_config=LLMConfig(),
        project_id=project_id, run_id=run.id, items=items,
        llm_complete=fake_judge('{"score": 80}'),
    )
    saved = await store.get_run(project_id, run.id)
    assert saved.folder_scores == {
        "血缘": {"avg": 80.0, "count": 1},
        "字段含义": {"avg": 80.0, "count": 1},
    }
    results = await store.list_results(run.id)
    assert {r.folder for r in results} == {"血缘", "字段含义"}


async def test_run_evaluation_handles_answer_failure(session_factory, project_id, monkeypatch):
    store = EvalStore(session_factory)
    it = await store.create_item(EvalItem(project_id=project_id, question="Q"))

    async def boom_answer(**kwargs):
        raise RuntimeError("检索/LLM 失败")

    monkeypatch.setattr(runner_mod, "answer_once", boom_answer)
    run = EvalRun(project_id=project_id, status="pending", item_count=1)
    await store.create_run(run)

    avg = await run_evaluation(
        store=store, repo=None, vectors=None, embedder=None, llm_config=LLMConfig(),
        project_id=project_id, run_id=run.id, items=[it], llm_complete=fake_judge('{"score": 50}'),
    )
    # 回答失败 → 该题 score=None,不计入均分;整轮仍 done
    assert avg is None
    saved = await store.get_run(project_id, run.id)
    assert saved.status == "done"
    results = await store.list_results(run.id)
    assert len(results) == 1 and results[0].score is None and "回答失败" in results[0].reason


async def test_run_evaluation_agent_chain_persists_sql_details(
    session_factory, project_id, monkeypatch
):
    store = EvalStore(session_factory)
    item = await store.create_item(EvalItem(
        project_id=project_id,
        question="登录 DAU 是多少?",
        target="agent_chain",
        expected_slugs=["bi_test.gameserver_login_benchmark"],
        criteria={
            "required_sql_terms": ["count(*)"],
            "forbidden_sql_terms": ["select *"],
        },
    ))

    async def fake_suggest(**kwargs):
        assert kwargs["question"] == item.question
        assert kwargs["executor"] is None
        return SqlSuggestion(
            question=item.question,
            rewritten_query="登录 DAU benchmark",
            tables=[{
                "slug": "bi_test.gameserver_login_benchmark",
                "title": "登录 benchmark 表",
                "score": 9.5,
                "has_semantics": True,
            }],
            sql="SELECT COUNT(*) FROM bi_test.gameserver_login_benchmark LIMIT 1000",
            explanation="统计登录记录。",
            validation={"ok": True, "notes": []},
            grounded=True,
        )

    monkeypatch.setattr(runner_mod, "suggest_sql", fake_suggest)
    run = EvalRun(project_id=project_id, status="pending", item_count=1)
    await store.create_run(run)
    await run_evaluation(
        store=store, repo=None, vectors=None, embedder=None,
        llm_config=LLMConfig(), project_id=project_id, run_id=run.id,
        items=[item], llm_complete=fake_judge('{"score": 88, "reason": "SQL 合理"}'),
    )

    result = (await store.list_results(run.id))[0]
    assert result.target == "agent_chain"
    assert result.recall_hit is True
    assert result.score == 100
    assert "SELECT COUNT(*)" in result.answer
    assert result.details["rewritten_query"] == "登录 DAU benchmark"
    assert result.details["validation"]["ok"] is True
    assert result.metrics["passed"] is True
    assert result.metrics["checks"]["table_hit"] is True
    assert result.metrics["checks"]["required_sql"] is True
    saved = await store.get_run(project_id, run.id)
    assert saved.capability_scores["agent_chain"]["pass_rate"] == 1.0


async def test_run_evaluation_agent_loop_persists_steps(
    session_factory, project_id, monkeypatch
):
    store = EvalStore(session_factory)
    item = await store.create_item(EvalItem(
        project_id=project_id,
        question="分析登录 DAU",
        target="agent_loop",
        expected_slugs=["bi_test.gameserver_login_benchmark"],
        criteria={"expected_actions": ["search_tables", "finalize"]},
    ))

    async def fake_loop(**kwargs):
        assert kwargs["max_steps"] > 0
        assert kwargs["max_sql_runs"] > 0
        assert kwargs["executor"] is None
        return SqlSuggestion(
            question=item.question,
            rewritten_query="",
            tables=[{
                "slug": "bi_test.gameserver_login_benchmark",
                "title": "登录 benchmark 表",
                "score": 0,
                "has_semantics": True,
            }],
            sql="SELECT COUNT(*) FROM bi_test.gameserver_login_benchmark LIMIT 1000",
            explanation="循环完成。",
            validation={"ok": True},
            grounded=True,
            mode="agent",
            steps=[
                {"step": 1, "action": "search_tables", "observation": "1 张候选表"},
                {"step": 2, "action": "finalize", "observation": "(finalize)"},
            ],
        )

    monkeypatch.setattr(runner_mod, "run_agent_loop", fake_loop)
    run = EvalRun(project_id=project_id, status="pending", item_count=1)
    await store.create_run(run)
    await run_evaluation(
        store=store, repo=None, vectors=None, embedder=None,
        llm_config=LLMConfig(), project_id=project_id, run_id=run.id,
        items=[item], llm_complete=fake_judge('{"score": 91, "reason": "循环合理"}'),
    )

    result = (await store.list_results(run.id))[0]
    assert result.target == "agent_loop"
    assert result.recall_hit is True
    assert result.details["mode"] == "agent"
    assert [step["action"] for step in result.details["steps"]] == [
        "search_tables", "finalize",
    ]
    assert result.metrics["checks"]["finalized"] is True
    assert result.metrics["checks"]["expected_actions"] is True
