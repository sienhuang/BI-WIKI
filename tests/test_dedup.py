"""入库自动去重(M10-2):高相似自动合并 / 中相似进审阅。

用 FakeEmbedder(词袋哈希)制造可控相似度:相同词 → 高相似;部分重叠 → 中相似。
"""

from __future__ import annotations

import pytest_asyncio

from app.domain.models import Page, Source
from app.domain.repository import PageFilter
from app.infra.vectors.base import ChunkVector
from app.services.ingest.pipeline import ingest_source
from app.services.llm.types import LLMConfig


class FakeLLM:
    def __init__(self, responses):
        self.responses = responses
        self.calls = 0

    async def __call__(self, config, messages) -> str:
        idx = self.calls
        self.calls += 1
        return self.responses[idx]


@pytest_asyncio.fixture
async def source(repo, store, project_id) -> Source:
    key = f"{project_id}/h/s.txt"
    await store.put(key, b"some source text")
    return await repo.create_source(
        Source(project_id=project_id, filename="new.txt", object_key=key, hash="h")
    )


async def _seed_page(repo, embedder, vectors, project_id, slug, title, body):
    """建一个已有页并写入其向量。"""
    p = await repo.upsert_page(
        Page(project_id=project_id, slug=slug, type="entity", title=title,
             body=body, frontmatter={"sources": ["old.pdf"]})
    )
    vec = (await embedder.embed([f"{title}\n{body}"]))[0]
    await vectors.upsert_chunks(
        str(project_id), str(p.id),
        [ChunkVector(chunk_index=0, heading="", text=body, vector=vec)],
    )
    return p


async def test_high_similarity_auto_merges(repo, store, embedder, vectors, project_id, source):
    # 已有页 alpha
    await _seed_page(repo, embedder, vectors, project_id, "alpha", "Alpha", "alpha beta gamma delta")
    # 生成一个内容几乎一样但 slug 不同的页 → 应自动合并,不新建
    gen = (
        "---FILE: wiki/entities/alpha-2.md---\n---\ntype: entity\ntitle: Alpha\n---\n"
        "alpha beta gamma delta\n---END FILE---"
    )
    res = await ingest_source(
        repo=repo, store=store, llm_config=LLMConfig(), project_id=project_id, source_id=source.id,
        llm_complete=FakeLLM(["[分析]", gen]), embedder=embedder, vectors=vectors,
        dedup_high=0.9, dedup_mid=0.5,
    )

    assert res.merged_count == 1
    assert await repo.get_page(project_id, "alpha-2") is None  # 没新建
    merged = await repo.get_page(project_id, "alpha")
    assert "new.txt" in merged.frontmatter["sources"]  # 新来源并入了


async def test_medium_similarity_makes_review(repo, store, embedder, vectors, project_id, source):
    await _seed_page(repo, embedder, vectors, project_id, "alpha", "Alpha", "alpha beta gamma delta")
    # 部分重叠(共享 alpha/beta)→ 中相似 → 照常建页 + 发审阅
    gen = (
        "---FILE: wiki/entities/beta.md---\n---\ntype: entity\ntitle: Beta\n---\n"
        "alpha beta epsilon zeta\n---END FILE---"
    )
    res = await ingest_source(
        repo=repo, store=store, llm_config=LLMConfig(), project_id=project_id, source_id=source.id,
        llm_complete=FakeLLM(["[分析]", gen]), embedder=embedder, vectors=vectors,
        dedup_high=0.99, dedup_mid=0.3,
    )

    assert res.merged_count == 0
    assert await repo.get_page(project_id, "beta") is not None  # 照常建了
    reviews = await repo.list_reviews(project_id)
    dups = [r for r in reviews if r.type == "duplicate"]
    assert len(dups) == 1 and "beta" in dups[0].pages


async def test_low_similarity_normal_create(repo, store, embedder, vectors, project_id, source):
    await _seed_page(repo, embedder, vectors, project_id, "alpha", "Alpha", "alpha beta gamma")
    gen = (
        "---FILE: wiki/entities/omega.md---\n---\ntype: entity\ntitle: Omega\n---\n"
        "完全不同 的 内容 xyz\n---END FILE---"
    )
    res = await ingest_source(
        repo=repo, store=store, llm_config=LLMConfig(), project_id=project_id, source_id=source.id,
        llm_complete=FakeLLM(["[分析]", gen]), embedder=embedder, vectors=vectors,
    )
    assert res.merged_count == 0
    assert await repo.get_page(project_id, "omega") is not None
    assert len(await repo.list_pages(project_id, PageFilter())) == 2  # alpha + omega
