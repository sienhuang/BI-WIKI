"""图快照构建:从页面 + 边构造 nodes/edges,支持全图或子图(focus + N 跳)。

节点用 slug 标识(稳定、可读);link_count = 无向度数。
移植自原 wiki-graph.ts 的 buildWikiGraph(去掉了文件遍历,改为查 DB 数据)。
"""

from __future__ import annotations

from collections import defaultdict

from pydantic import BaseModel, Field

from app.domain.models import Edge, Page


class GraphNode(BaseModel):
    slug: str
    title: str
    type: str
    link_count: int


class GraphEdge(BaseModel):
    source: str   # slug
    target: str   # slug


class GraphData(BaseModel):
    nodes: list[GraphNode] = Field(default_factory=list)
    edges: list[GraphEdge] = Field(default_factory=list)


def _directed_pairs(pages: list[Page], edges: list[Edge]) -> list[tuple[str, str]]:
    """把 (from_id, to_slug) 边转成 (from_slug, to_slug),仅保留两端都存在的边。"""
    slug_by_id = {str(p.id): p.slug for p in pages}
    node_slugs = {p.slug for p in pages}
    pairs: list[tuple[str, str]] = []
    for e in edges:
        fs = slug_by_id.get(str(e.from_id))
        ts = e.to_slug
        if fs and ts in node_slugs and fs != ts:
            pairs.append((fs, ts))
    return pairs


def graph_snapshot(
    pages: list[Page], edges: list[Edge], focus: str | None = None, depth: int = 1
) -> GraphData:
    node_by_slug = {p.slug: p for p in pages}
    pairs = _directed_pairs(pages, edges)

    adj: dict[str, set[str]] = defaultdict(set)
    for f, t in pairs:
        adj[f].add(t)
        adj[t].add(f)

    if focus is not None:
        if focus not in node_by_slug:
            return GraphData()
        kept = {focus}
        frontier = {focus}
        for _ in range(max(depth, 0)):
            nxt: set[str] = set()
            for n in frontier:
                nxt |= adj[n] - kept
            kept |= nxt
            frontier = nxt
    else:
        kept = set(node_by_slug.keys())

    nodes = [
        GraphNode(
            slug=s,
            title=node_by_slug[s].title,
            type=node_by_slug[s].type,
            link_count=len(adj[s]),
        )
        for s in kept
    ]

    seen: set[tuple[str, str]] = set()
    out_edges: list[GraphEdge] = []
    for f, t in pairs:
        if f in kept and t in kept and (f, t) not in seen:
            seen.add((f, t))
            out_edges.append(GraphEdge(source=f, target=t))

    return GraphData(nodes=nodes, edges=out_edges)
