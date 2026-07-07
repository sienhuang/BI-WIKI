"""Milvus 向量库实现。

pymilvus 的 MilvusClient 是同步 API,这里用 asyncio.to_thread 包成异步,避免阻塞事件循环。
单 collection 存所有项目的 chunk,用标量字段 project_id 过滤;主键 id = "<page_id>#<chunk_index>"。
新增标量字段 weight(页重要度):检索时 余弦×权重、min_weight 用 expr 下推过滤。
"""

from __future__ import annotations

import asyncio

from app.infra.vectors.base import ChunkVector, VectorHit

# schema 版本后缀:加了 weight 字段后必须换新 collection 重建(老 collection 无此字段)。
_SCHEMA_SUFFIX = "_w1"


class MilvusVectorStore:
    def __init__(self, uri: str, collection: str, dim: int):
        from pymilvus import MilvusClient

        self._client = MilvusClient(uri=uri)
        self._name = f"{collection}{_SCHEMA_SUFFIX}"  # 版本化:带 weight 字段的新集合
        self._dim = dim
        self._ensure_collection()

    def _ensure_collection(self) -> None:
        from pymilvus import DataType

        if self._client.has_collection(self._name):
            return
        schema = self._client.create_schema(auto_id=False, enable_dynamic_field=False)
        schema.add_field("id", DataType.VARCHAR, is_primary=True, max_length=512)
        schema.add_field("project_id", DataType.VARCHAR, max_length=64)
        schema.add_field("page_id", DataType.VARCHAR, max_length=64)
        schema.add_field("chunk_index", DataType.INT64)
        schema.add_field("heading", DataType.VARCHAR, max_length=1024)
        schema.add_field("text", DataType.VARCHAR, max_length=65535)
        schema.add_field("weight", DataType.FLOAT)
        schema.add_field("vector", DataType.FLOAT_VECTOR, dim=self._dim)

        index_params = self._client.prepare_index_params()
        index_params.add_index(field_name="vector", index_type="AUTOINDEX", metric_type="COSINE")
        self._client.create_collection(self._name, schema=schema, index_params=index_params)

    @staticmethod
    def _pk(page_id: str, idx: int) -> str:
        return f"{page_id}#{idx}"

    async def upsert_chunks(
        self, project_id: str, page_id: str, chunks: list[ChunkVector]
    ) -> None:
        def _do() -> None:
            # 覆盖式:先删该页旧 chunk,再插新的
            self._client.delete(self._name, filter=f'page_id == "{page_id}"')
            if not chunks:
                return
            rows = [
                {
                    "id": self._pk(page_id, ch.chunk_index),
                    "project_id": project_id,
                    "page_id": page_id,
                    "chunk_index": ch.chunk_index,
                    "heading": ch.heading[:1024],
                    "text": ch.text[:65535],
                    "weight": float(ch.weight if ch.weight is not None else 1.0),
                    "vector": ch.vector,
                }
                for ch in chunks
            ]
            self._client.insert(self._name, data=rows)

        await asyncio.to_thread(_do)

    async def search(
        self, project_id: str, query_vector: list[float], top_k: int, min_weight: float = 0.0
    ) -> list[VectorHit]:
        def _do() -> list[VectorHit]:
            expr = f'project_id == "{project_id}"'
            if min_weight > 0:
                expr += f" && weight >= {float(min_weight)}"  # 硬阈值下推引擎
            # 多召回一些(权重折分后会重排),保证核心页不因纯余弦名次略后被截断
            fetch = max(top_k * 4, 40)
            res = self._client.search(
                self._name,
                data=[query_vector],
                limit=fetch,
                filter=expr,
                output_fields=["page_id", "chunk_index", "weight"],
                search_params={"metric_type": "COSINE"},
                consistency_level="Strong",  # 保证刚 ingest 的向量立刻可被检索到
            )
            hits: list[VectorHit] = []
            for row in res[0]:
                ent = row.get("entity", row)
                w = float(ent.get("weight", 1.0) or 1.0)
                cos = float(row["distance"])  # COSINE metric → distance 即余弦相似度
                hits.append(
                    VectorHit(
                        page_id=ent["page_id"],
                        chunk_index=int(ent["chunk_index"]),
                        score=cos * w,    # 余弦×权重(检索重排)
                        raw_score=cos,    # 纯余弦(判重/阈值)
                    )
                )
            hits.sort(key=lambda h: h.score, reverse=True)
            return hits[:top_k]

        return await asyncio.to_thread(_do)

    async def delete_page(self, project_id: str, page_id: str) -> None:
        await asyncio.to_thread(
            lambda: self._client.delete(self._name, filter=f'page_id == "{page_id}"')
        )
