"""自进化① 端到端:eval 运行 → feedback → review → 建页/富化(靶向 refine 作业)全链路(经 API)。

覆盖闭环:
  - POST /eval/runs/{id}/feedback:缺页题产 missing-page、弱答题产 enrich-page review。
  - resolve「建页」→ 目标 concept 页生成(created_slug)。
  - resolve「富化」(目标是 entity 页)→ 调度靶向 refine modeling 作业(job_id),
    后台跑完把 semantic_model 写回该页;且失败问题作为 hint 到达了 LLM。
"""

from __future__ import annotations

import asyncio

import pytest_asyncio

from app.domain.models import Page
from app.services.eval.models import EvalItem, EvalResult, EvalRun

_SM_JSON = ('{"grain":["did"],"purpose":"付费设备表","time_column":"logymd",'
            '"columns":[{"name":"is_pay","role":"flag","biz":"是否付费"}],'
            '"metrics":[{"name":"付费设备数","expr":"count(distinct did)"}],'
            '"aliases":{"付费设备":"is_pay"}}')


class _CapturingLLM:
    """建模用 fake:恒返回合法 semantic model,并记下每次的 user prompt(验 hint 是否到达)。"""

    def __init__(self):
        self.user_prompts: list[str] = []

    async def __call__(self, config, messages) -> str:
        self.user_prompts.append(messages[-1].content)
        return _SM_JSON


@pytest_asyncio.fixture
async def project(client) -> str:
    r = await client.post("/api/v1/projects", json={"name": "feedback-e2e"})
    return r.json()["id"]


async def _seed_done_run(store, repo, project_id) -> EvalRun:
    """建一张 entity 页(弱答靶向)+ 一个 done 运行(缺页题 + 弱答题命中该 entity)。"""
    await repo.upsert_page(Page(
        project_id=project_id, slug="msdk_ads.pay", type="entity", title="msdk_ads.pay",
        body="**msdk_ads.pay** — 付费表\n\n## 列清单\n| did | string | 设备 |\n| is_pay | int | 付费 |",
        frontmatter={"database": "msdk_ads", "table": "pay", "layer": "ADS(应用)"},
    ))
    run = EvalRun(project_id=project_id, status="done", item_count=2)
    await store.create_run(run)
    miss = await store.create_item(EvalItem(
        project_id=project_id, question="退款政策是什么", expected_slugs=["faq.refund"]))
    weak = await store.create_item(EvalItem(project_id=project_id, question="付费设备怎么算"))
    await store.add_result(EvalResult(
        run_id=run.id, item_id=miss.id, question="退款政策是什么", recall_hit=False, refs=[]))
    await store.add_result(EvalResult(
        run_id=run.id, item_id=weak.id, question="付费设备怎么算", recall_hit=True, score=35,
        refs=[{"slug": "msdk_ads.pay"}]))
    return run


async def test_full_feedback_loop(app, client, project):
    import uuid

    store = app.state.eval_store
    repo = app.state.repo
    pid = uuid.UUID(project)
    run = await _seed_done_run(store, repo, pid)

    # ① feedback:缺页 + 弱答各产一条 review
    r = await client.post(f"/api/v1/projects/{project}/eval/runs/{run.id}/feedback")
    assert r.status_code == 202, r.text
    assert r.json()["created"] == 2

    reviews = (await client.get(f"/api/v1/projects/{project}/reviews?status=open")).json()
    by_type = {rv["type"]: rv for rv in reviews}
    assert set(by_type) == {"missing-page", "enrich-page"}

    # ② 缺页 → 建页
    mp = by_type["missing-page"]
    res = await client.post(
        f"/api/v1/projects/{project}/reviews/{mp['id']}/resolve", json={"action": "建页"})
    assert res.status_code == 200, res.text
    assert res.json()["created_slug"]
    assert res.json()["job_id"] is None

    # ③ 弱答(目标 entity 页)→ 富化触发靶向 refine 作业(带 hint)
    llm = _CapturingLLM()
    app.state.llm_complete = llm            # refine runner 经 provider 动态取到它
    ep = by_type["enrich-page"]
    assert ep["pages"] == ["msdk_ads.pay"]
    res = await client.post(
        f"/api/v1/projects/{project}/reviews/{ep['id']}/resolve", json={"action": "富化"})
    assert res.status_code == 200, res.text
    assert res.json()["created_slug"] is None
    job_id = res.json()["job_id"]
    assert job_id                            # 调度了靶向 refine 作业

    # 轮询作业完成
    for _ in range(100):
        await asyncio.sleep(0.02)
        j = (await client.get(f"/api/v1/jobs/{job_id}")).json()
        if j["status"] in ("done", "error"):
            assert j["status"] == "done", j
            break
    else:
        raise AssertionError("refine 作业未完成")

    # ④ 靶向 refine 把 semantic_model 写回了该 entity 页
    page = await repo.get_page(pid, "msdk_ads.pay")
    assert page.frontmatter.get("semantic_model", {}).get("grain") == ["did"]
    # ⑤ 失败问题作为 hint 到达了 LLM(针对性富化)
    assert any("付费设备怎么算" in p for p in llm.user_prompts)
