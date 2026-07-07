"""Ingest API 端到端测试:注入 fake LLM,验证「上传 → ingest → 页入库」闭环。"""

from __future__ import annotations

import pytest_asyncio

GENERATION = """---FILE: wiki/entities/openai.md---
---
type: entity
title: OpenAI
---
做 AI 的公司。
---END FILE---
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
    r = await client.post("/api/v1/projects", json={"name": "ingest-proj"})
    return r.json()["id"]


async def _wait_job(client, job_id, timeout_s=5.0):
    import asyncio

    deadline = asyncio.get_event_loop().time() + timeout_s
    while asyncio.get_event_loop().time() < deadline:
        j = await client.get(f"/api/v1/jobs/{job_id}")
        if j.json()["status"] in ("done", "error"):
            return j.json()
        await asyncio.sleep(0.02)
    raise AssertionError("job 未在超时内完成")


async def test_upload_then_ingest_async(app, client, project):
    # 注入 fake LLM(两步:分析 + 生成)
    app.state.llm_complete = FakeLLM(["[分析]", GENERATION])

    files = {"file": ("note.txt", "讲 OpenAI 的文章".encode(), "text/plain")}
    up = await client.post(f"/api/v1/projects/{project}/sources", files=files)
    sid = up.json()["id"]

    # 立即返回 202 + Job(pending/running)
    r = await client.post(f"/api/v1/projects/{project}/sources/{sid}/ingest")
    assert r.status_code == 202
    job = r.json()
    assert job["status"] in ("pending", "running")

    # 轮询直到完成
    done = await _wait_job(client, job["id"])
    assert done["status"] == "done", done
    assert done["result"]["page_count"] == 1
    assert done["result"]["written_slugs"] == ["openai"]

    # 页确实可通过 pages API 读到
    g = await client.get(f"/api/v1/projects/{project}/pages/openai")
    assert g.status_code == 200
    assert g.json()["title"] == "OpenAI"


async def test_get_missing_job_404(client):
    from uuid import uuid4

    r = await client.get(f"/api/v1/jobs/{uuid4()}")
    assert r.status_code == 404
