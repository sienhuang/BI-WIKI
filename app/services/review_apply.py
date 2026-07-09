"""review 反哺 wiki:resolve「Create Page」时,把 review 内容变成真实的 wiki 页。

移植自 llm_wiki review-view.tsx 的 Create Page 路径:按 review.type 推断页面类型,
用 title+description(+可深挖搜索词)建页,并建边、向量化(与 ingest 产出的页一致)。
Deep Research 路径依赖 Web 搜索,留待 M8-2。
"""

from __future__ import annotations

import json
import re
from uuid import UUID

from app.domain.models import Page, ReviewItem
from app.domain.repository import WikiRepository
from app.infra.vectors.base import VectorStore
from app.services.embedding import EmbeddingProvider
from app.services.glossary.models import GlossaryCandidate
from app.services.graph.links import extract_wikilinks

# review 类型 → 新建页的类型(对齐 llm_wiki 的 detectPageType)
_TYPE_MAP = {
    "missing-page": "concept",
    "contradiction": "query",
    "suggestion": "query",
    "duplicate": "concept",
}


def _slug(title: str) -> str:
    s = title.strip().lower()
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"[^\w\-]", "", s, flags=re.UNICODE)   # 保留词字符(含中文)+ 连字符
    return s or "review-page"


async def apply_create_page(
    *,
    repo: WikiRepository,
    embedder: EmbeddingProvider | None,
    vectors: VectorStore | None,
    project_id: UUID,
    review: ReviewItem,
    editor: str | None = None,
) -> str:
    """据 review 建一个 wiki 页,返回 slug。"""
    page_type = _TYPE_MAP.get(review.type, "query")
    slug = _slug(review.title)

    parts = [f"# {review.title}", ""]
    if review.description:
        parts.append(review.description)
    if review.search_queries:
        parts += ["", "## 可深挖", *[f"- {q}" for q in review.search_queries]]
    body = "\n".join(parts)

    page = Page(
        project_id=project_id,
        slug=slug,
        type=page_type,
        title=review.title,
        body=body,
        frontmatter={"origin": "review", "tags": []},
    )
    saved = await repo.upsert_page(page, editor=editor, reason="review")

    # 建边 + 向量化(与 ingest 一致,保证新页也进图谱/可检索)
    await repo.set_page_edges(project_id, saved.id, extract_wikilinks(body)) ##这个其实extract_wikilinks相对简单了，其实理论上是要额外的操作的。
    if embedder is not None and vectors is not None:
        try:
            from app.services.ingest.pipeline import _index_page

            await _index_page(vectors, embedder, project_id, saved)
        except Exception:  # noqa: BLE001 - 向量化失败不阻断建页
            pass

    return saved.slug


async def apply_enrich_page(
    *,
    repo: WikiRepository,
    embedder: EmbeddingProvider | None,
    vectors: VectorStore | None,
    project_id: UUID,
    review: ReviewItem,
    editor: str | None = None,
) -> str:
    """据 enrich-page review(自进化① 弱答),给 review.pages 首个现有页追加评测反馈段并重索引。

    目标页 = review.pages[0](弱答题检索到的页)。追加「## 评测反馈:待补充」段(失败问题 +
    裁判理由,来自 review.description),使该页含缺口信息、下轮检索更易命中。目标页不存在则退化为建页。
    返回被富化(或新建)的页 slug。
    """
    slug = review.pages[0] if review.pages else ""
    page = await repo.get_page(project_id, slug) if slug else None
    if page is None:
        # 目标页已不在(被删/改名)→ 缺口仍值得沉淀,退化为建页。
        return await apply_create_page(
            repo=repo, embedder=embedder, vectors=vectors,
            project_id=project_id, review=review, editor=editor,
        )

    section = "\n".join([
        "",
        "## 评测反馈:待补充",
        review.description or f"评测问题「{review.title}」在本页上回答质量偏低,请补充。",
    ])
    new_body = page.body.rstrip() + "\n" + section
    # 复用旧页改 body 时必须清空 content_hash,否则 upsert 按旧 hash 判为未变而跳过(§7.5 坑)。
    updated = page.model_copy(update={"body": new_body, "content_hash": ""})
    saved = await repo.upsert_page(updated, editor=editor, reason="eval-feedback-enrich")

    await repo.set_page_edges(project_id, saved.id, extract_wikilinks(new_body))
    if embedder is not None and vectors is not None:
        try:
            from app.services.ingest.pipeline import _index_page

            await _index_page(vectors, embedder, project_id, saved)
        except Exception:  # noqa: BLE001 - 向量化失败不阻断富化
            pass

    return saved.slug


_JSON_BLOCK = re.compile(r"```json\s*(\{.*?\})\s*```", re.DOTALL)


def _parse_glossary_candidate(review: ReviewItem) -> GlossaryCandidate:
    """从 review.description 末尾的 ```json 块还原候选;解析不到则从 title 退化。"""
    m = _JSON_BLOCK.search(review.description or "")
    if m:
        try:
            return GlossaryCandidate.model_validate_json(m.group(1))
        except (ValueError, json.JSONDecodeError):
            pass
    # 退化:title 形如「无尽对决(词条候选)」,取括号前的词
    term = re.split(r"[（(]", review.title.strip())[0].strip() or review.title.strip()
    return GlossaryCandidate(term=term)


async def apply_create_glossary(
    *,
    repo: WikiRepository,
    embedder: EmbeddingProvider | None,
    vectors: VectorStore | None,
    project_id: UUID,
    review: ReviewItem,
    editor: str | None = None,
) -> str:
    """据 glossary-term review 建一个 type=glossary 页,返回 slug。

    body 格式对齐 rewrite._glossary_context 的消费方式(把「谁→展开成什么」写在 title+body 前部)。
    """
    c = _parse_glossary_candidate(review)
    slug = "gloss-" + _slug(c.term)

    parts = [f"别名/中文名:{'、'.join([c.term, *c.aliases])}"]
    if c.expansions:
        parts.append(f"对应库/前缀:{'、'.join(c.expansions)}")
    if c.note:
        parts.append(f"说明:{c.note}")
    body = "\n".join(parts)

    page = Page(
        project_id=project_id,
        slug=slug,
        type="glossary",
        title=c.term,
        body=body,
        frontmatter={"origin": "glossary-miner", "tags": ["自进化"], "evidence_qids": []},
    )
    saved = await repo.upsert_page(page, editor=editor, reason="glossary-miner")

    await repo.set_page_edges(project_id, saved.id, extract_wikilinks(body))
    if embedder is not None and vectors is not None:
        try:
            from app.services.ingest.pipeline import _index_page

            await _index_page(vectors, embedder, project_id, saved)
        except Exception:  # noqa: BLE001 - 向量化失败不阻断建页
            pass

    return saved.slug
