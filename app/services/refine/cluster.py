"""聚类(知识库二次提炼 P2)——**语义聚类做主路,内容无关**。

主路:对每个页取代表文本(标题+摘要)→ embedding → MiniBatchKMeans 聚类。表/文档/概念一视同仁。
可选提示:页若是表(带 database/layer),先按 db×layer 便宜预分桶,只对超大桶做语义细分——省 embedding;
         页若无结构(文档等),直接纯语义聚类。
embedder 缺失时退化:有结构走 db×layer 切分,无结构按大小硬切(无语义,仅兜底)。
"""

from __future__ import annotations

import asyncio
import math
from collections import defaultdict
from dataclasses import dataclass, field

# 分层权威度(子串匹配;仅表格场景有意义,无 layer 时为 1.0)
_LAYER_RANK = [("ads", 6), ("dws", 5), ("dwd", 4), ("dm", 4), ("dwm", 3), ("dim", 3), ("ods", 2)]


def _layer_priority(layer: str) -> float:
    low = (layer or "").lower()
    for k, v in _LAYER_RANK:
        if k in low:
            return float(v)
    return 1.0


@dataclass
class Item:
    """聚类的通用单元(任何页都能构造,不绑表格)。"""

    slug: str
    repr_text: str          # 用于 embedding 的代表文本(标题 + 摘要)
    db: str = ""            # 可选结构提示(表格才有)
    layer: str = ""
    weight: float = 1.0


@dataclass
class Cluster:
    key: str
    items: list[Item] = field(default_factory=list)

    @property
    def priority(self) -> float:
        if not self.items:
            return 0.0
        avg_w = sum(i.weight for i in self.items) / len(self.items)
        layer = self.items[0].layer
        return _layer_priority(layer) + avg_w

    @property
    def label(self) -> str:
        """供 digest 展示:库/分层(表格)或纯语义簇号。"""
        it = self.items[0] if self.items else None
        if it and (it.db or it.layer):
            return f"{it.db} / {it.layer}".strip(" /")
        return self.key


async def semantic_clusters(
    items: list[Item], *, embedder, target_size: int = 40, batch: int = 256, random_state: int = 0
) -> list[Cluster]:
    """纯语义聚类:分批 embed 代表文本 → MiniBatchKMeans。簇数 ≈ ceil(n/target_size)。"""
    import numpy as np
    from sklearn.cluster import MiniBatchKMeans

    n = len(items)
    if n == 0:
        return []
    k = max(1, min(n, math.ceil(n / target_size)))
    if k == 1:
        return [Cluster("c0", list(items))]

    # 分批 embedding(短文本;页本身已流式读取,这里只持有向量)
    vecs: list[list[float]] = []
    for i in range(0, n, batch):
        embs = await embedder.embed([it.repr_text for it in items[i:i + batch]])
        vecs.extend(embs)
    arr = np.asarray(vecs, dtype="float32")
    labels = await asyncio.to_thread(
        lambda: MiniBatchKMeans(
            n_clusters=k, n_init=3, random_state=random_state, batch_size=max(256, batch)
        ).fit_predict(arr)
    )
    buckets: dict[int, list[Item]] = defaultdict(list)
    for it, lab in zip(items, labels):
        buckets[int(lab)].append(it)
    return [Cluster(f"c{lab}", its) for lab, its in sorted(buckets.items())]


def _struct_buckets(items: list[Item]) -> dict[str, list[Item]]:
    groups: dict[str, list[Item]] = defaultdict(list)
    for it in items:
        key = f"{it.db}|{it.layer}" if (it.db or it.layer) else "_"
        groups[key].append(it)
    return groups


def _size_chunks(items: list[Item], target_size: int) -> list[Cluster]:
    """无 embedder、无结构时的兜底:纯按大小硬切(无语义)。"""
    return [
        Cluster(f"chunk#{i // target_size}", items[i:i + target_size])
        for i in range(0, len(items), target_size)
    ]


async def build_clusters(
    items: list[Item], *, embedder=None, target_size: int = 40, use_db_layer_hint: bool = True
) -> list[Cluster]:
    """聚类主入口。

    - 有 embedder(常态):语义聚类做主路;页带结构且开了 hint → 先 db×layer 预分桶、大桶内语义细分。
    - 无 embedder(兜底):有结构按 db×layer 切,无结构按大小硬切。
    """
    if not items:
        return []
    has_struct = any((it.db or it.layer) for it in items)

    if embedder is None:
        if has_struct:
            out: list[Cluster] = []
            for key, group in _struct_buckets(items).items():
                for j, c in enumerate(_size_chunks(group, target_size)):
                    out.append(Cluster(f"{key}|{c.key}", c.items))
            out.sort(key=lambda c: c.priority, reverse=True)
            return out
        return _size_chunks(items, target_size)

    # 语义主路
    if not (use_db_layer_hint and has_struct):
        clusters = await semantic_clusters(items, embedder=embedder, target_size=target_size)
        clusters.sort(key=lambda c: c.priority, reverse=True)
        return clusters

    # 表格:db×layer 预分桶(便宜)→ 小桶直接成簇、大桶语义细分(省 embedding)
    out = []
    for key, group in _struct_buckets(items).items():
        if len(group) <= target_size:
            out.append(Cluster(key, group))
        else:
            for c in await semantic_clusters(group, embedder=embedder, target_size=target_size):
                out.append(Cluster(f"{key}|{c.key}", c.items))
    out.sort(key=lambda c: c.priority, reverse=True)
    return out
