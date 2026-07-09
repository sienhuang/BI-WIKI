"""自进化④ 阶段 C:measure_glossary_impact —— 建词条前后检索 recall/score 度量。"""

from __future__ import annotations

import json

from app.domain.models import Page, ReviewItem
from app.services.glossary.measure import (
    _expansions_from_body,
    _globs_from_expansions,
    measure_glossary_impact,
)
from app.services.glossary.models import GlossaryCandidate
from app.services.llm.client import config_from_settings
from app.services.review_apply import apply_create_glossary


# ── 纯函数单测 ──
def test_globs_from_expansions():
    # 纯代号 → 包含式;已含通配符 → 原样
    assert _globs_from_expansions(["mlbb"]) == ["*mlbb*"]
    assert _globs_from_expansions(["ml_ods*"]) == ["ml_ods*"]
    assert _globs_from_expansions(["MLBB", "mlbb", ""]) == ["*mlbb*"]   # 归一小写 + 去重 + 丢空


def test_expansions_from_body():
    body = "别名/中文名:无尽对决、ML\n对应库/前缀:mlbb、ml_ods*\n说明:手游"
    assert _expansions_from_body(body) == ["mlbb", "ml_ods*"]
    assert _expansions_from_body("没有那一行") == []


# ── 集成:before(原查询)vs after(强制改写)──
async def _fake_rewrite_llm(cfg, msgs):
    """改写器的 LLM:把「无尽对决」展开成库标识 mlbb。"""
    return "mlbb 日活"


async def test_measure_after_beats_before(repo, project_id, embedder, vectors):
    # 目标库标识页:只含英文 mlbb + 无原始中文问题的任何 token(保证 before 命不中)
    await repo.upsert_page(Page(
        project_id=project_id, slug="metric.mlbb.dau", type="metric",
        title="MLBB DAU", body="mlbb daily active users metric",
    ))
    # 建 glossary 词条:无尽对决 → mlbb(供改写展开 + 度量读 expansions)
    c = GlossaryCandidate(term="无尽对决", aliases=["ML"], expansions=["mlbb"], note="手游")
    review = ReviewItem(
        project_id=project_id, type="glossary-term", title="无尽对决(词条候选)",
        description="举证\n\n```json\n" + json.dumps(c.model_dump(), ensure_ascii=False) + "\n```",
    )
    slug = await apply_create_glossary(
        repo=repo, embedder=embedder, vectors=vectors, project_id=project_id, review=review,
    )

    res = await measure_glossary_impact(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=_fake_rewrite_llm, llm_config=config_from_settings(),
        project_id=project_id, questions=["无尽对决 的日活"], slug=slug,
    )

    assert res.expansions == ["mlbb"]
    assert res.globs == ["*mlbb*"]
    assert res.question_count == 1
    # 库标识页只在改写后才被检索到 → recall 从 0 提到 1
    assert res.before_recall == 0.0
    assert res.after_recall == 1.0
    item = res.items[0]
    assert item.rewritten == "mlbb 日活"
    assert "metric.mlbb.dau" not in item.before_refs
    assert "metric.mlbb.dau" in item.after_refs


async def test_measure_no_expansions_recall_none(repo, project_id, embedder, vectors):
    """无 expansions(无 recall 标准)→ recall 为 None,只出 score。"""
    await repo.upsert_page(Page(
        project_id=project_id, slug="gloss-x", type="glossary",
        title="某词", body="别名/中文名:某词",
    ))
    res = await measure_glossary_impact(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=_fake_rewrite_llm, llm_config=config_from_settings(),
        project_id=project_id, questions=["某词 的指标"], slug="gloss-x",
    )
    assert res.expansions == [] and res.globs == []
    assert res.before_recall is None and res.after_recall is None
    assert res.question_count == 1
