"""图谱 API 端到端:经 ingest 建边 → GET graph / related。"""

from __future__ import annotations

import asyncio

import pytest_asyncio

# 两个页,openai 正文链接到 gpt-4
GENERATION = """---FILE: wiki/entities/openai.md---
---
type: entity
title: OpenAI
---
做 AI 的公司,代表产品 [[gpt-4]]。
---END FILE---

---FILE: wiki/entities/gpt-4.md---
---
type: entity
title: GPT-4
---
OpenAI 的模型。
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
    r = await client.post("/api/v1/projects", json={"name": "graph-proj"})
    return r.json()["id"]


async def _ingest(app, client, project):
    app.state.llm_complete = FakeLLM(["[分析]", GENERATION])
    files = {"file": ("d.txt", b"openai gpt-4", "text/plain")}
    up = await client.post(f"/api/v1/projects/{project}/sources", files=files)
    sid = up.json()["id"]
    r = await client.post(f"/api/v1/projects/{project}/sources/{sid}/ingest")
    jid = r.json()["id"]
    for _ in range(50):
        await asyncio.sleep(0.02)
        j = await client.get(f"/api/v1/jobs/{jid}")
        if j.json()["status"] in ("done", "error"):
            assert j.json()["status"] == "done", j.json()
            return


async def test_graph_api(app, client, project):
    await _ingest(app, client, project)

    g = await client.get(f"/api/v1/projects/{project}/graph")
    data = g.json()
    slugs = {n["slug"] for n in data["nodes"]}
    assert {"openai", "gpt-4"} <= slugs
    # openai → gpt-4 的边存在
    assert any(e["source"] == "openai" and e["target"] == "gpt-4" for e in data["edges"])


async def test_related_api(app, client, project):
    await _ingest(app, client, project)
    r = await client.get(f"/api/v1/projects/{project}/pages/openai/related")
    rel = r.json()
    # gpt-4 与 openai 直接链接 + 同 type,应出现且分数 > 0
    assert any(item["slug"] == "gpt-4" and item["score"] > 0 for item in rel)
