"""VectorStore 抽象:按 chunk 存向量、按 query 向量检索。

业务层只认这个接口,不关心底下是 Milvus、pgvector 还是内存。
"""

from __future__ import annotations

from typing import Protocol

from pydantic import BaseModel


class ChunkVector(BaseModel):
    chunk_index: int
    heading: str
    text: str
    vector: list[float]
    weight: float = 1.0   # 所属页的重要度;检索时 余弦×权重,核心表当下就靠前


class VectorHit(BaseModel):
    page_id: str
    chunk_index: int
    score: float       # 余弦相似度 × 页权重(已折入),检索重排用,越大越相关
    raw_score: float   # 纯余弦相似度 ∈ [-1, 1],不含页权重;判重/阈值比较用


class VectorStore(Protocol):
    async def upsert_chunks(
        self, project_id: str, page_id: str, chunks: list[ChunkVector]
    ) -> None:
        """覆盖式写入某页的所有 chunk 向量(先删旧再插新)。"""
        ...

    async def search(
        self, project_id: str, query_vector: list[float], top_k: int, min_weight: float = 0.0
    ) -> list[VectorHit]:
        """向量检索。min_weight>0 时按页 weight 过滤;命中分已折入页权重(余弦×权重)。"""
        ...

    async def delete_page(self, project_id: str, page_id: str) -> None:
        ...
