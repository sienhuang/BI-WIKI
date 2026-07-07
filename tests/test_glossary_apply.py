"""自进化④ apply_create_glossary:review(带 json 块)→ type=glossary 页。"""

from __future__ import annotations

import json

from app.domain.models import ReviewItem
from app.services.glossary.miner import _build_description
from app.services.glossary.models import GlossaryCandidate
from app.services.review_apply import _parse_glossary_candidate, apply_create_glossary


def test_parse_candidate_from_description_json_block():
    c = GlossaryCandidate(
        term="无尽对决", aliases=["决胜巅峰", "ML"], expansions=["ml_ods*", "MLBB"],
        note="手游", freq=3, user_count=2, example_questions=["无尽对决日活"],
    )
    review = ReviewItem(
        project_id=__import__("uuid").uuid4(), type="glossary-term",
        title="无尽对决(词条候选)", description=_build_description(c),
    )
    parsed = _parse_glossary_candidate(review)
    assert parsed.term == "无尽对决"
    assert parsed.expansions == ["ml_ods*", "MLBB"]


def test_parse_candidate_falls_back_to_title():
    review = ReviewItem(
        project_id=__import__("uuid").uuid4(), type="glossary-term",
        title="某业务词(词条候选)", description="没有 json 块",
    )
    assert _parse_glossary_candidate(review).term == "某业务词"


async def test_apply_creates_glossary_page(repo, project_id, embedder, vectors):
    c = GlossaryCandidate(
        term="无尽对决", aliases=["决胜巅峰", "ML"], expansions=["ml_ods*", "MLBB"],
        note="一款手游",
    )
    review = ReviewItem(
        project_id=project_id, type="glossary-term", title="无尽对决(词条候选)",
        description="举证若干\n\n```json\n" + json.dumps(c.model_dump(), ensure_ascii=False) + "\n```",
    )
    slug = await apply_create_glossary(
        repo=repo, embedder=embedder, vectors=vectors,
        project_id=project_id, review=review, editor="tester",
    )
    assert slug == "gloss-无尽对决"

    page = await repo.get_page(project_id, slug)
    assert page is not None
    assert page.type == "glossary"
    assert page.title == "无尽对决"
    assert "ml_ods*" in page.body and "MLBB" in page.body   # 展开写进 body(改写器靠它)
    assert "决胜巅峰" in page.body                            # 别名
    assert page.frontmatter.get("origin") == "glossary-miner"
