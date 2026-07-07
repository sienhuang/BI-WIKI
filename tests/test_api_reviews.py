"""Reviews API 端到端:经 ingest 产出审阅项 → 列出 → 解决。"""

from __future__ import annotations

import asyncio

import pytest_asyncio

GENERATION = """---FILE: wiki/entities/openai.md---
---
type: entity
title: OpenAI
---
做 AI 的公司。
---END FILE---

---REVIEW: missing-page | 缺少 GPT-4 页---
分析里提到 GPT-4 但没有专页。
OPTIONS: Create Page | Skip
SEARCH: gpt-4 architecture | gpt-4 capabilities
---END REVIEW---
"""


class FakeLLM:
    def __init__(self, responses):
        self.responses = responses
        self.calls = 0

    async def __call__(self, config, messages) -> str:
        idx = self.calls
        self.calls += 1
        return self.responses[idx]


@pytest_asyncio.fixture
async def project(client) -> str:
    r = await client.post("/api/v1/projects", json={"name": "review-proj"})
    return r.json()["id"]


async def _ingest_and_wait(app, client, project) -> None:
    app.state.llm_complete = FakeLLM(["[分析]", GENERATION])
    files = {"file": ("n.txt", b"about gpt-4", "text/plain")}
    up = await client.post(f"/api/v1/projects/{project}/sources", files=files)
    sid = up.json()["id"]
    r = await client.post(f"/api/v1/projects/{project}/sources/{sid}/ingest")
    job_id = r.json()["id"]
    for _ in range(50):
        await asyncio.sleep(0.02)
        j = await client.get(f"/api/v1/jobs/{job_id}")
        if j.json()["status"] in ("done", "error"):
            assert j.json()["status"] == "done", j.json()
            return
    raise AssertionError("ingest 未完成")


async def test_reviews_created_and_resolved(app, client, project):
    await _ingest_and_wait(app, client, project)

    # 列出:有一条 missing-page,带搜索词
    lst = await client.get(f"/api/v1/projects/{project}/reviews")
    items = lst.json()
    assert len(items) == 1
    rv = items[0]
    assert rv["type"] == "missing-page"
    assert rv["search_queries"] == ["gpt-4 architecture", "gpt-4 capabilities"]
    assert rv["status"] == "open"

    # 非法 action 被拒
    bad = await client.post(
        f"/api/v1/projects/{project}/reviews/{rv['id']}/resolve",
        json={"action": "乱编的动作"},
    )
    assert bad.status_code == 400

    # 合法 action 解决(Skip 不建页)
    ok = await client.post(
        f"/api/v1/projects/{project}/reviews/{rv['id']}/resolve",
        json={"action": "Skip"},
    )
    assert ok.status_code == 200
    body = ok.json()
    assert body["review"]["status"] == "resolved"
    assert body["review"]["resolved_action"] == "Skip"
    assert body["created_slug"] is None

    # 按 status 过滤
    open_only = await client.get(
        f"/api/v1/projects/{project}/reviews", params={"status": "open"}
    )
    assert open_only.json() == []


async def test_resolve_create_page_feeds_back(app, client, project):
    """resolve「Create Page」→ 真的建一个 wiki 页(反哺)。"""
    await _ingest_and_wait(app, client, project)
    rv = (await client.get(f"/api/v1/projects/{project}/reviews")).json()[0]

    ok = await client.post(
        f"/api/v1/projects/{project}/reviews/{rv['id']}/resolve",
        json={"action": "Create Page"},
    )
    assert ok.status_code == 200
    slug = ok.json()["created_slug"]
    assert slug   # 建了页

    # 新页确实进了知识库,内容含 review 标题
    page = await client.get(f"/api/v1/projects/{project}/pages/{slug}")
    assert page.status_code == 200
    assert rv["title"] in page.json()["body"]
    assert page.json()["frontmatter"].get("origin") == "review"
