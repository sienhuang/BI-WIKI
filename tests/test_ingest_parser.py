"""FILE / REVIEW 块解析测试。"""

from __future__ import annotations

from app.services.ingest.parser import parse_file_blocks, parse_review_blocks

SAMPLE = """---FILE: wiki/entities/openai.md---
---
type: entity
title: OpenAI
tags: [ai, company]
sources: ["paper.pdf"]
---
# OpenAI
做 AI 的公司,见 [[gpt-4]]。
---END FILE---

---FILE: wiki/concepts/chain-of-thought.md---
---
type: concept
title: 思维链
---
一种提示技术。
---END FILE---

---REVIEW: contradiction | 规模与推理的矛盾---
两篇来源对此结论不一致。
OPTIONS: Create Page | Skip
SEARCH: scaling laws reasoning | emergent abilities llm
---END REVIEW---
"""


def test_parse_file_blocks():
    files = parse_file_blocks(SAMPLE)
    assert len(files) == 2

    a = files[0]
    assert a.type == "entity"
    assert a.slug == "openai"
    assert a.title == "OpenAI"
    assert a.frontmatter["tags"] == ["ai", "company"]
    assert "[[gpt-4]]" in a.body
    assert "type" not in a.frontmatter  # type/title 提到列里,不留在 frontmatter

    b = files[1]
    assert b.type == "concept"
    assert b.slug == "chain-of-thought"
    assert b.title == "思维链"


def test_parse_review_blocks():
    reviews = parse_review_blocks(SAMPLE)
    assert len(reviews) == 1
    r = reviews[0]
    assert r.type == "contradiction"
    assert "矛盾" in r.title
    assert r.options == ["Create Page", "Skip"]
    assert len(r.search) == 2
    assert "OPTIONS:" not in r.description  # 描述里不含结构化行


def test_type_inferred_from_frontmatter_when_path_unknown():
    text = "---FILE: notes/foo.md---\n---\ntype: thesis\ntitle: T\n---\nbody\n---END FILE---"
    files = parse_file_blocks(text)
    assert files[0].type == "thesis"
    assert files[0].slug == "foo"
