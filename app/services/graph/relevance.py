"""4 信号关联推荐(移植自原 graph-relevance.ts)。

给定 focus 页,对其余页打分,返回最相关的:
  - 直接链接(focus↔候选 任一方向):  +3.0
  - 共享来源(frontmatter.sources 交集):+4.0 × 共享数
  - Adamic-Adar(共同邻居,稀有邻居权重高):×1.5
  - 类型亲和(同 type):                +1.0
"""

from __future__ import annotations

import math
from collections import defaultdict

from pydantic import BaseModel, Field

from app.domain.models import Edge, Page


class RelatedPage(BaseModel):
    slug: str
    title: str
    type: str
    score: float
    signals: dict = Field(default_factory=dict)


def related_pages(
    pages: list[Page], edges: list[Edge], focus_slug: str, k: int = 10
) -> list[RelatedPage]:
    node_by_slug = {p.slug: p for p in pages}
    if focus_slug not in node_by_slug:
        return []

    slug_by_id = {str(p.id): p.slug for p in pages}
    adj: dict[str, set[str]] = defaultdict(set)
    for e in edges:
        fs = slug_by_id.get(str(e.from_id))
        ts = e.to_slug
        if fs and ts in node_by_slug and fs != ts:
            adj[fs].add(ts)
            adj[ts].add(fs)

    deg = {s: len(adj[s]) for s in node_by_slug}
    sources = {p.slug: set(p.frontmatter.get("sources") or []) for p in pages}
    types = {p.slug: p.type for p in pages}

    f_neigh = adj[focus_slug]
    f_src = sources[focus_slug]
    f_type = types[focus_slug]

    out: list[RelatedPage] = []
    for slug, page in node_by_slug.items():
        if slug == focus_slug:
            continue
        signals: dict = {}
        score = 0.0

        if slug in f_neigh:
            score += 3.0
            signals["direct"] = 3.0

        shared_src = f_src & sources[slug]
        if shared_src:
            v = 4.0 * len(shared_src)
            score += v
            signals["source_overlap"] = v

        shared_neigh = f_neigh & adj[slug]
        if shared_neigh:
            aa = sum(1.0 / math.log(deg[n] + 1) for n in shared_neigh if deg[n] > 1) * 1.5
            if aa > 0:
                score += aa
                signals["adamic_adar"] = round(aa, 3)

        if types[slug] == f_type:
            score += 1.0
            signals["type_affinity"] = 1.0

        if score > 0:
            out.append(
                RelatedPage(
                    slug=slug, title=page.title, type=page.type, score=round(score, 3), signals=signals
                )
            )

    out.sort(key=lambda r: r.score, reverse=True)
    return out[:k]
