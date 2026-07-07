"""搜索 API + ingest 自动向量化测试。"""

from __future__ import annotations

import pytest_asyncio

from app.domain.models import Source
from app.services.ingest.pipeline import ingest_source
from app.services.llm.types import LLMConfig

GENERATION = """---FILE: wiki/entities/celeborn.md---
---
type: entity
title: Apache Celeborn
---
远程 shuffle 服务,用于 Spark。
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
    r = await client.post("/api/v1/projects", json={"name": "search-proj"})
    return r.json()["id"]


async def test_search_api_keyword_path(client, project):
    # 直接建页(不经 ingest,向量库为空 → 走关键词路)
    await client.put(
        f"/api/v1/projects/{project}/pages/celeborn",
        json={"type": "entity", "title": "Apache Celeborn", "body": "远程 shuffle 服务"},
    )
    await client.put(
        f"/api/v1/projects/{project}/pages/spark",
        json={"type": "entity", "title": "Spark", "body": "计算引擎"},
    )

    r = await client.post(f"/api/v1/projects/{project}/search", json={"query": "celeborn"})
    assert r.status_code == 200
    hits = r.json()
    assert hits and hits[0]["slug"] == "celeborn"


async def test_ingest_populates_vectors(repo, store, embedder, vectors, project_id):
    # 准备一个 source
    key = f"{project_id}/h/doc.txt"
    await store.put(key, b"about celeborn")
    src = await repo.create_source(
        Source(project_id=project_id, filename="doc.txt", object_key=key, hash="h")
    )

    await ingest_source(
        repo=repo,
        store=store,
        llm_config=LLMConfig(),
        project_id=project_id,
        source_id=src.id,
        llm_complete=FakeLLM(["[分析]", GENERATION]),
        embedder=embedder,
        vectors=vectors,
    )

    # 向量库里应能搜到这页
    page = await repo.get_page(project_id, "celeborn")
    qvec = (await embedder.embed(["远程 shuffle 服务"]))[0]
    hits = await vectors.search(str(project_id), qvec, top_k=5)
    assert any(h.page_id == str(page.id) for h in hits)
