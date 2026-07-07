"""知识图谱:wikilink 提取 + 图快照 + 子图 + 4 信号关联。"""

from __future__ import annotations

from uuid import uuid4

from app.domain.models import Edge, Page
from app.services.graph.build import graph_snapshot
from app.services.graph.links import extract_wikilinks
from app.services.graph.relevance import related_pages


def test_extract_wikilinks():
    body = "见 [[openai]] 和 [[gpt-4|GPT-4 模型]],还有 [[ openai ]]。"
    links = extract_wikilinks(body)
    assert links == ["openai", "gpt-4", "openai"]  # 取 | 前;去空格;不去重(由 repo 去重)


def _pages(pid):
    return [
        Page(id=uuid4(), project_id=pid, slug="a", type="entity", title="A",
             frontmatter={"sources": ["s1.pdf"]}),
        Page(id=uuid4(), project_id=pid, slug="b", type="entity", title="B",
             frontmatter={"sources": ["s1.pdf"]}),
        Page(id=uuid4(), project_id=pid, slug="c", type="concept", title="C", frontmatter={}),
    ]


def _edges(pages, pid):
    by = {p.slug: p for p in pages}
    return [
        Edge(project_id=pid, from_id=by["a"].id, to_slug="b"),
        Edge(project_id=pid, from_id=by["b"].id, to_slug="c"),
        Edge(project_id=pid, from_id=by["a"].id, to_slug="missing"),  # 悬空,应被忽略
    ]


def test_graph_snapshot_full():
    pid = uuid4()
    pages = _pages(pid)
    g = graph_snapshot(pages, _edges(pages, pid))
    assert {n.slug for n in g.nodes} == {"a", "b", "c"}
    assert {(e.source, e.target) for e in g.edges} == {("a", "b"), ("b", "c")}  # 悬空被丢
    a = next(n for n in g.nodes if n.slug == "a")
    assert a.link_count == 1  # a 只连 b(missing 不算)


def test_graph_subgraph_focus_depth():
    pid = uuid4()
    pages = _pages(pid)
    edges = _edges(pages, pid)
    # 以 a 为中心 1 跳:a, b(不含 c)
    g1 = graph_snapshot(pages, edges, focus="a", depth=1)
    assert {n.slug for n in g1.nodes} == {"a", "b"}
    # 2 跳:a, b, c
    g2 = graph_snapshot(pages, edges, focus="a", depth=2)
    assert {n.slug for n in g2.nodes} == {"a", "b", "c"}


def test_related_pages_signals():
    pid = uuid4()
    pages = _pages(pid)
    edges = _edges(pages, pid)
    rel = related_pages(pages, edges, "a", k=10)
    by = {r.slug: r for r in rel}
    # b:直接链接(+3)+ 共享来源 s1.pdf(+4)+ 同 type entity(+1) = 8
    assert by["b"].score == 8.0
    assert "direct" in by["b"].signals and "source_overlap" in by["b"].signals
    # b 应排在 c 前
    assert rel[0].slug == "b"
