"""内存向量库测试:upsert + 余弦检索 + 项目隔离 + 删除。"""

from __future__ import annotations

from app.infra.vectors.base import ChunkVector
from app.infra.vectors.memory import MemoryVectorStore


def _cv(idx: int, vec: list[float]) -> ChunkVector:
    return ChunkVector(chunk_index=idx, heading="", text=f"c{idx}", vector=vec)


async def test_search_returns_nearest():
    store = MemoryVectorStore()
    await store.upsert_chunks("p1", "pageA", [_cv(0, [1.0, 0.0]), _cv(1, [0.0, 1.0])])

    hits = await store.search("p1", [0.9, 0.1], top_k=2)
    assert hits[0].page_id == "pageA"
    assert hits[0].chunk_index == 0  # 与 [1,0] 最相近
    assert hits[0].score > hits[1].score


async def test_project_isolation():
    store = MemoryVectorStore()
    await store.upsert_chunks("p1", "a", [_cv(0, [1.0, 0.0])])
    await store.upsert_chunks("p2", "b", [_cv(0, [1.0, 0.0])])
    hits = await store.search("p1", [1.0, 0.0], top_k=5)
    assert {h.page_id for h in hits} == {"a"}  # 不串项目


async def test_delete_page():
    store = MemoryVectorStore()
    await store.upsert_chunks("p1", "a", [_cv(0, [1.0, 0.0])])
    await store.delete_page("p1", "a")
    assert await store.search("p1", [1.0, 0.0], top_k=5) == []
