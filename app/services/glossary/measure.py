"""自进化④ 阶段 C:量化 glossary 词条对检索的贡献(建词条前后 recall/score)。

一个 glossary 词条只有在改写开启时(rewrite 读 glossary 页把业务名展开成库标识)才生效。
所以在词条**已建好**之后,对该词条的举证问题各跑两次检索:
  - before:原始查询(改写关)——≈词条不存在时的检索(该词条正是这些问题当初答不好的原因)。
  - after :rewrite_query(force=True) 改写后(改写开)——新词条已在 glossary 里,能被展开。
比较两者的 top_score(检索最高分)与 recall(检索页 slug 是否命中该词条 expansions 派生的 glob)。

纯确定性度量(不调裁判 LLM 判答案质量——那是自进化点②的活);只需要改写用的 llm_complete。
"""

from __future__ import annotations

import logging
from fnmatch import fnmatch
from uuid import UUID

from pydantic import BaseModel, Field

from app.domain.repository import WikiRepository
from app.infra.vectors.base import VectorStore
from app.services.chat import retrieve_context
from app.services.embedding import EmbeddingProvider
from app.services.llm.types import ChatMessage, LLMConfig
from app.services.search.rewrite import rewrite_query
from typing import Awaitable, Callable

logger = logging.getLogger("biwiki.glossary")

LlmComplete = Callable[[LLMConfig, list[ChatMessage]], Awaitable[str]]


class QuestionImpact(BaseModel):
    """单个举证问题的 before/after 明细。"""

    question: str
    rewritten: str = ""                    # after 用的改写后查询(改写关时=原问)
    before_top: float = 0.0                # before 检索最高分
    after_top: float = 0.0                 # after 检索最高分
    before_hit: bool | None = None         # before 是否命中 expansions glob(无 glob 时 None)
    after_hit: bool | None = None
    before_refs: list[str] = Field(default_factory=list)   # 检索到的 slug(便于肉眼看)
    after_refs: list[str] = Field(default_factory=list)


class GlossaryImpactResult(BaseModel):
    """一批举证问题的聚合度量。数值可直接抄进设计文档进度日志。"""

    slug: str | None = None                # 被度量的 glossary 页(若给)
    expansions: list[str] = Field(default_factory=list)    # 用于判 recall 的库前缀
    globs: list[str] = Field(default_factory=list)         # expansions 派生的匹配模式
    question_count: int = 0
    before_avg_top: float = 0.0
    after_avg_top: float = 0.0
    before_recall: float | None = None     # 命中 glob 的问题占比(有 glob 时)
    after_recall: float | None = None
    items: list[QuestionImpact] = Field(default_factory=list)


def _globs_from_expansions(expansions: list[str]) -> list[str]:
    """把 expansions(库前缀/代号)变成 slug 匹配模式。已含 * 的原样保留,另补 *e* 包含式。"""
    globs: list[str] = []
    for e in expansions:
        e = (e or "").strip().lower()
        if not e:
            continue
        if "*" in e or "?" in e:
            globs.append(e)
        else:
            globs.append(f"*{e}*")
    # 去重保序
    seen: set[str] = set()
    out: list[str] = []
    for g in globs:
        if g not in seen:
            seen.add(g)
            out.append(g)
    return out


def _expansions_from_body(body: str) -> list[str]:
    """从 glossary 页正文的「对应库/前缀:」行解析出 expansions(顿号分隔)。"""
    for ln in (body or "").splitlines():
        ln = ln.strip()
        if ln.startswith("对应库/前缀"):
            # 兼容全角/半角冒号
            after = ln.replace("对应库/前缀", "", 1).lstrip(":: ").strip()
            return [x.strip() for x in after.split("、") if x.strip()]
    return []


def _top_and_hit(refs: list[dict], globs: list[str]) -> tuple[float, bool | None, list[str]]:
    """从检索 refs 算 (最高分, 是否命中任一 glob, slug 列表)。无 glob → hit=None。"""
    slugs = [str(r.get("slug", "")) for r in refs]
    top = max((float(r.get("score", 0.0) or 0.0) for r in refs), default=0.0)
    if not globs:
        return top, None, slugs
    hit = any(fnmatch(s.lower(), g) for s in slugs for g in globs)
    return top, hit, slugs


async def measure_glossary_impact(
    *,
    repo: WikiRepository,
    vectors: VectorStore,
    embedder: EmbeddingProvider,
    llm_complete: LlmComplete,
    llm_config: LLMConfig,
    project_id: UUID,
    questions: list[str],
    slug: str | None = None,
    expansions: list[str] | None = None,
) -> GlossaryImpactResult:
    """对举证问题跑 before(原查询)/after(强制改写)两次检索,量化 glossary 词条贡献。

    expansions 来源优先级:显式传入 > 从 slug 指向的 glossary 页正文解析。用于判 recall。
    """
    exps = list(expansions or [])
    if not exps and slug:
        page = await repo.get_page(project_id, slug)
        if page is not None:
            exps = _expansions_from_body(page.body)
    globs = _globs_from_expansions(exps)

    items: list[QuestionImpact] = []
    qs = [q.strip() for q in questions if q and q.strip()]
    for q in qs:
        # before:原始查询(不改写),≈词条不存在时的检索
        _, before_refs = await retrieve_context(
            repo=repo, vectors=vectors, embedder=embedder, project_id=project_id, query=q,
        )
        # after:强制改写(绕过全局开关),新词条已在 glossary 里能被展开
        rewritten, _ = await rewrite_query(
            llm_complete=llm_complete, llm_config=llm_config,
            repo=repo, vectors=vectors, embedder=embedder, project_id=project_id,
            query=q, force=True,
        )
        _, after_refs = await retrieve_context(
            repo=repo, vectors=vectors, embedder=embedder, project_id=project_id,
            query=rewritten, exact_query=q,
        )
        b_top, b_hit, b_slugs = _top_and_hit(before_refs, globs)
        a_top, a_hit, a_slugs = _top_and_hit(after_refs, globs)
        items.append(QuestionImpact(
            question=q, rewritten=rewritten,
            before_top=round(b_top, 4), after_top=round(a_top, 4),
            before_hit=b_hit, after_hit=a_hit,
            before_refs=b_slugs, after_refs=a_slugs,
        ))

    n = len(items)
    before_avg = round(sum(i.before_top for i in items) / n, 4) if n else 0.0
    after_avg = round(sum(i.after_top for i in items) / n, 4) if n else 0.0
    before_recall = after_recall = None
    if globs and n:
        before_recall = round(sum(1 for i in items if i.before_hit) / n, 4)
        after_recall = round(sum(1 for i in items if i.after_hit) / n, 4)

    return GlossaryImpactResult(
        slug=slug, expansions=exps, globs=globs, question_count=n,
        before_avg_top=before_avg, after_avg_top=after_avg,
        before_recall=before_recall, after_recall=after_recall, items=items,
    )
