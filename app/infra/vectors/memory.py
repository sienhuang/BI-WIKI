"""内存向量库实现(测试/本地小规模用)。纯 Python 余弦相似度,无外部依赖。"""

from __future__ import annotations

import math

from app.infra.vectors.base import ChunkVector, VectorHit


def _cosine(a: list[float], b: list[float]) -> float:
    if not a or not b:
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


class MemoryVectorStore:
    def __init__(self) -> None:
        # (project_id, page_id) -> list[ChunkVector]
        self._data: dict[tuple[str, str], list[ChunkVector]] = {}

    async def upsert_chunks(
        self, project_id: str, page_id: str, chunks: list[ChunkVector]
    ) -> None:
        self._data[(project_id, page_id)] = list(chunks)

    async def search(
        self, project_id: str, query_vector: list[float], top_k: int, min_weight: float = 0.0
    ) -> list[VectorHit]:
        hits: list[VectorHit] = []
        for (pid, page_id), chunks in self._data.items():
            if pid != project_id:
                continue
            for ch in chunks:
                w = ch.weight if ch.weight is not None else 1.0
                if min_weight > 0 and w < min_weight:
                    continue  # 硬阈值:低权页直接排除
                cos = _cosine(query_vector, ch.vector)
                hits.append(
                    VectorHit(
                        page_id=page_id,
                        chunk_index=ch.chunk_index,
                        score=cos * w,    # 权重折进分数(检索重排)
                        raw_score=cos,    # 纯余弦(判重/阈值)
                    )
                )
        hits.sort(key=lambda h: h.score, reverse=True)
        return hits[:top_k]

    async def delete_page(self, project_id: str, page_id: str) -> None:
        self._data.pop((project_id, page_id), None)
