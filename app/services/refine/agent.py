"""RefineAgent —— 知识库二次提炼核心(自包含,靠注入依赖)。

P1 只做**纯规则治理扫描**:流式读 entity 页 → 抽 TableInfo → 规则扫描 → 落 finding 页 + review。
依赖全部经构造注入(repo / vectors / embedder),不 import web 层 → 将来可整体搬进独立进程
(见 docs/knowledge-refinement-design.md §11)。P2/P3 的聚类 + LLM 提炼会在本类上扩展。
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Awaitable, Callable
from uuid import UUID

from app.domain.models import Page, ReviewItem
from app.domain.repository import PageFilter
from app.services.refine.governance import GovFinding, TableInfo, run_all

logger = logging.getLogger(__name__)

ProgressCb = Callable[[str], Awaitable[None]] | None
_GOV_TAG = "治理"
# 二次提炼只产抽象知识页(表实体由确定性渲染负责,不在这里重造)
_KNOWLEDGE_TYPES = {"concept", "finding", "methodology", "synthesis", "thesis"}
_DEDUP_HIGH = 0.92         # 与已有知识页向量相似度 ≥ 此值 → 视为重复,跳过
_REFINE_TAG = "二次提炼"


def _approx_tokens(s: str) -> int:
    """粗略 token 估算(中文为主,约 1.5~3 char/token);仅用于预算累计,不求精确。"""
    return len(s or "") // 3


def _parse_table_comment(body: str) -> str:
    """从 body 首行 `**全名** — 注释` 解析表注释;无分隔或为空则返回 ""。"""
    if not body:
        return ""
    first = body.strip().splitlines()[0] if body.strip() else ""
    for sep in (" — ", " – ", " - ", "—"):
        if sep in first:
            return first.split(sep, 1)[1].strip()
    return ""


def _cluster_digest(c, max_items: int = 40) -> str:
    """把一个簇压成紧凑摘要喂给 LLM:簇标签 + 每条(slug + 摘要),按重要度取前 N。内容无关。"""
    items = sorted(c.items, key=lambda i: i.weight, reverse=True)[:max_items]
    lines = [f"## 簇:{c.label}(共 {len(c.items)} 条)"]
    for it in items:
        # repr_text 形如 "标题 摘要";摘要部分截断展示
        note = it.repr_text.strip()[:80]
        lines.append(f"- {it.slug}" + (f" | {note}" if note else ""))
    if len(c.items) > max_items:
        lines.append(f"- …(还有 {len(c.items) - max_items} 条略)")
    return "\n".join(lines)


def _clean_links(s: str) -> str:
    """把 [[slug]] 还原成纯文字(回写进表页时不保留指向别处的 wikilink 语法)。"""
    import re
    return re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)


def _excerpt_for(finding_body: str, entity_slug: str, max_len: int = 180) -> str:
    """从 finding 正文里摘出**讲到这张表**的那句洞察(含 [[entity]] 的行;自指换成「本表」)。"""
    target = f"[[{entity_slug}]]"
    for line in (finding_body or "").splitlines():
        line = line.strip()
        if target in line and not line.startswith("#"):
            return _clean_links(line.replace(target, "本表")).strip()[:max_len]
    # 兜底:首个非标题、非空段落
    for line in (finding_body or "").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and not line.startswith("|"):
            return _clean_links(line).strip()[:max_len]
    return ""


def _repr_text(p: Page) -> str:
    """每页的聚类代表文本(标题 + 摘要)。内容无关:表用注释、文档用正文摘要。"""
    title = p.title or p.slug
    comment = _parse_table_comment(p.body)        # 表:首行 `**名** — 注释`
    if comment:
        summary = comment
    else:                                          # 文档/其它:正文摘要(跳过首行标题,取前 200 字)
        body = (p.body or "").strip()
        rest = body.split("\n", 1)[1] if "\n" in body else body
        summary = rest.strip()[:200]
    return f"{title} {summary}".strip()


def _table_info(p: Page) -> TableInfo:
    fm = p.frontmatter or {}
    db = str(fm.get("database") or (p.slug.split(".", 1)[0] if "." in p.slug else ""))
    tbl = str(fm.get("table") or (p.slug.split(".", 1)[1] if "." in p.slug else p.slug))
    return TableInfo(
        slug=p.slug,
        database=db,
        table=tbl,
        layer=str(fm.get("layer") or ""),
        weight=float(p.weight) if p.weight is not None else 1.0,
        table_comment=_parse_table_comment(p.body),
    )


@dataclass
class RefineResult:
    findings: list[str] = field(default_factory=list)   # 写出的 finding 页 slug
    reviews: int = 0
    scanned: int = 0
    backfed: int = 0                                     # 被回写洞察的 entity 数
    modeled: int = 0                                     # 被建语义模型的 entity 数
    processed: int = 0                                   # 实际处理(尝试)过的 簇/表 数
    budget_hit: bool = False                             # 是否因预算用尽提前停(未覆盖全部)
    failures: dict = field(default_factory=dict)         # 失败原因 → 次数(llm/parse/persist/…)


class RefineAgent:
    def __init__(
        self,
        *,
        repo,
        vectors=None,
        embedder=None,
        llm_complete=None,
        llm_config=None,
        prompts=None,
        batch: int = 1000,
    ):
        self.repo = repo
        self.vectors = vectors
        self.embedder = embedder
        self.llm_complete = llm_complete   # P2 LLM 提炼用;governance 不需要
        self.llm_config = llm_config
        self.prompts = prompts             # PromptRegistry,渲染 table_knowledge 提示
        self.batch = batch
        # 靶向富化的重点提示(如 eval 失败问题):run_* 开头设置,LLM 调用点拼进 user prompt。
        # 每个 job 新建一个 agent 实例,故实例级存储无并发串扰。
        self._focus_hint = ""

    def _hint_block(self) -> str:
        """有 focus_hint 时,返回拼进 user prompt 的重点补足段;否则空串。"""
        if not self._focus_hint:
            return ""
        return (
            "\n\n【重点补足】以下评测问题此前未被很好地回答,请针对性补足本页缺失的口径/字段/示例:\n"
            f"{self._focus_hint}"
        )

    async def _stream_tables(self, project_id: UUID) -> tuple[list[TableInfo], dict]:
        """分批流式读 entity 页 → 轻量 TableInfo,避免一次性把全量 body 搬进内存。"""
        tables: list[TableInfo] = []
        id_to_slug: dict = {}
        offset = 0
        while True:
            pages = await self.repo.list_pages(
                project_id, PageFilter(type="entity", limit=self.batch, offset=offset)
            )
            if not pages:
                break
            for p in pages:
                tables.append(_table_info(p))
                id_to_slug[p.id] = p.slug
            offset += len(pages)
            if len(pages) < self.batch:
                break
        return tables, id_to_slug

    async def _stream_items(self, project_id: UUID, exclude_types: set[str]):
        """分批流式读页 → 通用聚类单元 Item(标题+摘要),跳过 exclude_types(我们自己产的知识页)。

        内容无关:不限定 type(表/文档/概念都收),只排除二次提炼的产物,避免把输出喂回输入。
        """
        from app.services.refine.cluster import Item

        items: list[Item] = []
        offset = 0
        while True:
            pages = await self.repo.list_pages(project_id, PageFilter(limit=self.batch, offset=offset))
            if not pages:
                break
            for p in pages:
                if p.type in exclude_types:
                    continue
                fm = p.frontmatter or {}
                db = str(fm.get("database") or (p.slug.split(".", 1)[0] if "." in p.slug else ""))
                items.append(Item(
                    slug=p.slug, repr_text=_repr_text(p), db=db,
                    layer=str(fm.get("layer") or ""),
                    weight=float(p.weight) if p.weight is not None else 1.0,
                ))
            offset += len(pages)
            if len(pages) < self.batch:
                break
        return items

    async def _connected_slugs(self, project_id: UUID, id_to_slug: dict) -> set[str]:
        """图谱里出现过(作为边的任一端)的 slug 集合;其余即孤儿。"""
        connected: set[str] = set()
        for e in await self.repo.list_edges(project_id):
            connected.add(e.to_slug)
            s = id_to_slug.get(e.from_id)
            if s:
                connected.add(s)
        return connected

    async def _write_finding(self, project_id: UUID, gf: GovFinding) -> str:
        slug = f"gov.{gf.kind}"
        page = Page(
            project_id=project_id,
            slug=slug,
            type="finding",
            title=gf.title,
            body=f"# {gf.title}\n\n{gf.body_md}",
            frontmatter={
                "tags": [_GOV_TAG, "governance"],
                "governance_kind": gf.kind,
                "affected_count": gf.count,
            },
        )
        saved = await self.repo.upsert_page(page, editor="refine-agent", reason="governance-scan")
        if self.vectors is not None and self.embedder is not None:
            try:
                from app.services.ingest.steps.helpers import _index_page
                await _index_page(self.vectors, self.embedder, project_id, saved)
            except Exception as e:  # noqa: BLE001 - 索引失败不影响页已落库
                logger.warning("index finding %s failed: %s", slug, e)
        return slug

    async def run_governance(self, project_id: UUID, on_progress: ProgressCb = None) -> RefineResult:
        async def emit(msg: str) -> None:
            if on_progress:
                await on_progress(msg)

        await emit("扫描已入库表…")
        tables, id_to_slug = await self._stream_tables(project_id)
        await emit(f"已扫描 {len(tables)} 张表,计算血缘连通…")
        connected = await self._connected_slugs(project_id, id_to_slug)

        await emit("运行治理规则…")
        findings = run_all(tables, connected)

        written: list[str] = []
        reviews = 0
        for gf in findings:
            slug = await self._write_finding(project_id, gf)
            written.append(slug)
            if gf.make_review:
                await self.repo.create_review(ReviewItem(
                    project_id=project_id,
                    type="suggestion",
                    title=gf.title,
                    description=f"涉及 {gf.count} 项。详见 [[{slug}]]。",
                    options=["确认/治理", "忽略"],
                    pages=gf.affected[:50],
                ))
                reviews += 1
            await emit(f"产出 finding:{gf.title}({gf.count})")

        return RefineResult(findings=written, reviews=reviews, scanned=len(tables))

    # ── P2:聚类 + 逐簇 LLM 提炼 ──
    async def _is_dup_knowledge(self, project_id: UUID, f) -> bool:
        """对已有**知识页**做向量判重(避免跨簇/跨轮重复生成同一抽象知识)。"""
        if self.vectors is None or self.embedder is None:
            return False
        from app.services.ingest.steps.helpers import _find_duplicate
        dup = await _find_duplicate(self.vectors, self.embedder, project_id, f, None)
        if dup is None or dup.raw_score < _DEDUP_HIGH:
            return False
        matched = await self.repo.get_page_by_id(project_id, UUID(dup.page_id))
        return matched is not None and matched.type in _KNOWLEDGE_TYPES and matched.slug != f.slug

    async def _persist_knowledge(self, project_id: UUID, f, cluster_key: str) -> str | None:
        from app.services.graph.links import extract_wikilinks
        from app.services.ingest.steps.helpers import _index_page

        if await self._is_dup_knowledge(project_id, f):
            return None
        fm = dict(f.frontmatter)
        tags = list(fm.get("tags") or [])
        if _REFINE_TAG not in tags:
            tags.append(_REFINE_TAG)
        fm["tags"] = tags
        fm["refined_from"] = cluster_key
        page = Page(project_id=project_id, slug=f.slug, type=f.type, title=f.title, body=f.body, frontmatter=fm)
        saved = await self.repo.upsert_page(page, editor="refine-agent", reason="refine")
        await self.repo.set_page_edges(project_id, saved.id, extract_wikilinks(saved.body))
        if self.vectors is not None and self.embedder is not None:
            try:
                await _index_page(self.vectors, self.embedder, project_id, saved)
            except Exception as e:  # noqa: BLE001
                logger.warning("index refined %s failed: %s", saved.slug, e)
        return saved.slug

    async def _backfeed(self, project_id: UUID, knowledge_slugs: list[str]) -> int:
        """把本轮知识页的要点回写进它们引用的 entity 页(模式 2:写回 entity)。

        对每个被引用的 entity,从图谱**重新推导**它当前的全部知识反链(完整、幂等),
        写入 `frontmatter.derived_insights` + body「相关洞察」段,并重新索引 → entity 正文
        从此带上这些业务词,搜得到。
        """
        from collections import defaultdict

        from app.services.graph.links import extract_wikilinks
        from app.services.ingest.steps.helpers import _index_page
        from app.services.page_insights import apply_insights

        # 1) 本轮知识页引用了哪些 entity(只处理这些,避免每轮全库重扫)
        affected: set[str] = set()
        for ks in knowledge_slugs:
            kp = await self.repo.get_page(project_id, ks)
            if kp:
                affected.update(extract_wikilinks(kp.body))
        if not affected:
            return 0

        # 2) 这些 entity 的全部入边(可能来自多轮/多个知识页)
        incoming: dict[str, set] = defaultdict(set)
        for e in await self.repo.list_edges(project_id):
            if e.to_slug in affected:
                incoming[e.to_slug].add(e.from_id)

        kp_cache: dict = {}

        async def _as_knowledge(fid):
            if fid not in kp_cache:
                p = await self.repo.get_page_by_id(project_id, fid)
                kp_cache[fid] = p if (p and p.type in _KNOWLEDGE_TYPES) else None
            return kp_cache[fid]

        count = 0
        for ent_slug, fids in incoming.items():
            insights = []
            for fid in fids:
                p = await _as_knowledge(fid)
                if p:
                    insights.append({
                        "from": p.slug,
                        "title": p.title,
                        "point": _excerpt_for(p.body, ent_slug),   # 关于本表的具体洞察摘录
                    })
            if not insights:
                continue
            ent = await self.repo.get_page(project_id, ent_slug)
            if ent is None or ent.type in _KNOWLEDGE_TYPES:   # 只回写非知识页(entity 等)
                continue
            insights.sort(key=lambda x: x["from"])
            fm = dict(ent.frontmatter)
            fm["derived_insights"] = insights
            body = apply_insights(ent.body, insights)
            saved = await self.repo.upsert_page(
                Page(project_id=project_id, slug=ent.slug, type=ent.type,
                     title=ent.title, body=body, frontmatter=fm),
                editor="refine-agent", reason="backfeed",
            )
            await self.repo.set_page_edges(project_id, saved.id, extract_wikilinks(saved.body))
            if self.vectors is not None and self.embedder is not None:
                try:
                    await _index_page(self.vectors, self.embedder, project_id, saved)
                except Exception as e:  # noqa: BLE001
                    logger.warning("reindex backfed %s failed: %s", ent_slug, e)
            count += 1
        return count

    async def _refine_cluster(self, project_id: UUID, c, max_per_cluster: int) -> dict:
        """单簇提炼(供并发):渲染提示 → LLM → 解析 → 落知识页 + review。永不抛(失败返回 err)。"""
        from app.services.ingest.parser import parse_file_blocks, parse_review_blocks
        from app.services.ingest.prompt_registry import render_template
        from app.services.llm.types import ChatMessage, Role

        out = {"written": [], "reviews": 0, "tokens": 0, "files": 0, "err": None, "label": c.label}
        digest = _cluster_digest(c, max_per_cluster)
        sys_prompt = await self.prompts.render(
            project_id, "table_knowledge",
            {"purpose": "", "schema": "", "source_filename": c.key}, "pipeline",
        )
        user_tmpl = await self.prompts.render(project_id, "table_knowledge_user", {}, "pipeline")
        user = render_template(user_tmpl, {"digest": digest}) + self._hint_block()
        try:
            text = await self.llm_complete(
                self.llm_config,
                [ChatMessage(role=Role.system, content=sys_prompt),
                 ChatMessage(role=Role.user, content=user)],
            )
        except Exception as e:  # noqa: BLE001 - 单簇 LLM 失败不影响其它
            out["err"] = str(e)
            return out
        out["tokens"] = _approx_tokens(sys_prompt) + _approx_tokens(user) + _approx_tokens(text)
        files = [f for f in parse_file_blocks(text) if f.type in _KNOWLEDGE_TYPES]
        out["files"] = len(files)
        for f in files:
            try:
                slug = await self._persist_knowledge(project_id, f, c.key)
            except Exception as e:  # noqa: BLE001 - 单页落库失败不影响其它
                logger.warning("persist refined %s failed: %s", f.slug, e)
                continue
            if slug:
                out["written"].append(slug)
        for r in parse_review_blocks(text):
            try:
                await self.repo.create_review(ReviewItem(
                    project_id=project_id, type=r.type or "suggestion",
                    title=r.title, description=r.description,
                    options=r.options or ["确认/治理", "忽略"], pages=r.pages,
                ))
                out["reviews"] += 1
            except Exception:  # noqa: BLE001
                pass
        return out

    async def run_refine(
        self,
        project_id: UUID,
        *,
        budget_tokens: int = 500_000,
        max_per_cluster: int = 40,
        concurrency: int = 5,
        max_clusters: int | None = None, ##为了测试，跑前几个cluster。
        only_slugs: set[str] | None = None,
        focus_hint: str | None = None,
        on_progress: ProgressCb = None,
    ) -> RefineResult:
        """聚类全量表 → 按优先级逐簇 LLM 提炼跨表知识,落 concept/finding/methodology/synthesis。

        预算(≈token)用尽即停,下轮可续(簇按优先级稳定排序)。需注入 llm_complete/llm_config/prompts。
        only_slugs 非空:只对这些 slug 的页聚类提炼(靶向);focus_hint:重点补足的评测问题。
        """
        if not (self.llm_complete and self.llm_config and self.prompts):
            raise ValueError("run_refine 需要注入 llm_complete / llm_config / prompts")

        self._focus_hint = focus_hint or ""
        import asyncio

        from app.services.refine.cluster import build_clusters

        async def emit(msg: str) -> None:
            if on_progress:
                await on_progress(msg)

        await emit("扫描已入库页…")
        items = await self._stream_items(project_id, _KNOWLEDGE_TYPES)
        if only_slugs:   # 靶向:只对指定 slug 的页聚类提炼
            items = [it for it in items if it.slug in only_slugs]
        await emit(f"已扫描 {len(items)} 条,语义聚类中…")
        clusters = await build_clusters(items, embedder=self.embedder, target_size=max_per_cluster)
        conc = max(1, concurrency)
        await emit(f"{len(clusters)} 个簇,并发 {conc} 逐簇提炼(预算 {budget_tokens // 1000}K tokens)…")

        if max_clusters:   # 限流(快速试跑):取前 N 个高优先级簇(已按优先级降序)
            clusters = clusters[:max_clusters]
            await emit(f"(限流)只处理前 {len(clusters)} 个高优先级簇")

        spent = 0
        written: list[str] = []
        reviews = 0
        done = 0
        # 按并发上限分批 gather;批间检查预算(超出至多一批,可接受)。单簇异常隔离不拖垮整批。
        i = 0
        while i < len(clusters):
            if spent >= budget_tokens:
                await emit(f"预算用尽,停在 {done}/{len(clusters)} 簇(已用 {spent // 1000}K)")
                break
            batch = clusters[i:i + conc]
            results = await asyncio.gather(
                *[self._refine_cluster(project_id, c, max_per_cluster) for c in batch],
                return_exceptions=True,
            )
            for r in results:
                done += 1
                if isinstance(r, Exception):
                    logger.warning("refine cluster 异常(跳过): %s", r)
                    continue
                written.extend(r["written"])
                reviews += r["reviews"]
                spent += r["tokens"]
            i += conc
            await emit(f"已处理 {done}/{len(clusters)} 簇,累计 {len(written)} 知识页(已用 {spent // 1000}K)")

        # 回写:把知识要点反哺进被引用的 entity 页(模式 2)
        backfed = 0
        if written:
            await emit("回写洞察到被引用的表页…")
            backfed = await self._backfeed(project_id, written)
            await emit(f"已回写 {backfed} 张表页的「相关洞察」段")
        return RefineResult(findings=written, reviews=reviews, scanned=len(items), backfed=backfed)

    # ── modeling:逐表生成 NL2SQL 语义模型,写回 entity ──
    async def _model_one_table(self, project_id: UUID, ti: TableInfo) -> dict:
        """对一张表 LLM 建模 → 写回 frontmatter.semantic_model + body「语义模型」段。永不抛。"""
        from app.services.graph.links import extract_wikilinks
        from app.services.ingest.steps.helpers import _index_page
        from app.services.llm.types import ChatMessage, Role
        from app.services.semantic_model import (
            apply_semantic_model,
            parse_semantic_model,
            strip_semantic_model,
        )

        out = {"modeled": 0, "tokens": 0, "slug": ti.slug, "err": None}
        page = await self.repo.get_page(project_id, ti.slug)
        if page is None:
            out["err"] = "no_page"
            logger.warning("建模 %s 跳过:页不存在", ti.slug)
            return out
        sys_prompt = await self.prompts.render(project_id, "table_modeling", {}, "pipeline")
        src_body = strip_semantic_model(page.body)   # 不把上轮模型喂回输入
        user = (
            f"表:{page.title}\n库:{ti.database}\n分层:{ti.layer}\n\n"
            f"以下是该表的元数据页(含列清单与血缘):\n\n{src_body}"
            f"{self._hint_block()}"
        )
        try:
            text = await self.llm_complete(
                self.llm_config,
                [ChatMessage(role=Role.system, content=sys_prompt),
                 ChatMessage(role=Role.user, content=user)],
            )
        except Exception as e:  # noqa: BLE001
            out["err"] = f"llm:{e}"
            logger.warning("建模 %s LLM 失败: %s", ti.slug, e)
            return out
        out["tokens"] = _approx_tokens(sys_prompt) + _approx_tokens(user) + _approx_tokens(text)
        sm = parse_semantic_model(text)
        if not sm:
            out["err"] = "parse"
            raw = text or ""
            flat = raw.replace("\n", "\\n")
            # 记够诊断:总长 + 头尾片段(截断时尾部能看出是否缺收尾 })
            snippet = flat[:300] if len(flat) <= 600 else f"{flat[:300]} … {flat[-300:]}"
            logger.warning(
                "建模 %s 解析失败:LLM 输出非合法 JSON(len=%d): %s",
                ti.slug, len(raw), snippet,
            )
            return out   # 解析失败 → 跳过,不写脏数据
        fm = dict(page.frontmatter)
        fm["semantic_model"] = sm
        body = apply_semantic_model(page.body, sm)
        try:
            saved = await self.repo.upsert_page(
                Page(project_id=project_id, slug=page.slug, type=page.type,
                     title=page.title, body=body, frontmatter=fm),
                editor="refine-agent", reason="modeling",
            )
            await self.repo.set_page_edges(project_id, saved.id, extract_wikilinks(saved.body))
            if self.vectors is not None and self.embedder is not None:
                try:
                    await _index_page(self.vectors, self.embedder, project_id, saved)
                except Exception as e:  # noqa: BLE001
                    logger.warning("reindex modeled %s failed: %s", ti.slug, e)
            out["modeled"] = 1
        except Exception as e:  # noqa: BLE001
            out["err"] = f"persist:{e}"
            logger.warning("建模 %s 落库失败: %s", ti.slug, e)
        return out

    async def run_modeling(
        self,
        project_id: UUID,
        *,
        budget_tokens: int = 500_000,
        concurrency: int = 5,
        max_tables: int | None = None,
        only_slugs: set[str] | None = None,
        focus_hint: str | None = None,
        on_progress: ProgressCb = None,
    ) -> RefineResult:
        """逐表(按权威层+重要度优先)LLM 生成 NL2SQL 语义模型并写回 entity。预算封顶、并发分批。

        only_slugs 非空:只建模这些 slug 的表(靶向,供 eval→refine 闭环补薄弱页);focus_hint:重点补足的评测问题。
        """
        if not (self.llm_complete and self.llm_config and self.prompts):
            raise ValueError("run_modeling 需要注入 llm_complete / llm_config / prompts")

        self._focus_hint = focus_hint or ""
        import asyncio

        from app.services.refine.cluster import _layer_priority

        async def emit(msg: str) -> None:
            if on_progress:
                await on_progress(msg)

        await emit("列出待建模的表…")
        tables, _ = await self._stream_tables(project_id)
        if only_slugs:   # 靶向:只建模指定 slug 的表
            tables = [t for t in tables if t.slug in only_slugs]
        tables.sort(key=lambda t: _layer_priority(t.layer) + t.weight, reverse=True)
        if max_tables:   # 限流(快速试跑):取前 N 张高优先级表
            tables = tables[:max_tables]
        conc = max(1, concurrency)
        await emit(f"{len(tables)} 张表,并发 {conc} 逐表建模(预算 {budget_tokens // 1000}K tokens)…")

        spent = 0
        modeled = 0
        done = 0
        budget_hit = False
        fails: dict[str, int] = {}
        i = 0
        while i < len(tables):
            if spent >= budget_tokens:
                await emit(f"预算用尽,停在 {done}/{len(tables)} 表(已用 {spent // 1000}K)")
                budget_hit = True
                break
            batch = tables[i:i + conc]
            results = await asyncio.gather(
                *[self._model_one_table(project_id, t) for t in batch],
                return_exceptions=True,
            )
            for r in results:
                done += 1
                if isinstance(r, Exception):
                    logger.warning("建模表 异常(跳过): %s", r)
                    fails["exception"] = fails.get("exception", 0) + 1
                    continue
                spent += r["tokens"]
                modeled += r["modeled"]
                if r.get("err"):   # 失败原因(llm/parse/persist/no_page)聚合,便于排查
                    reason = r["err"].split(":", 1)[0]
                    fails[reason] = fails.get(reason, 0) + 1
            i += conc
            fb = f" 失败 {sum(fails.values())}({', '.join(f'{k}:{v}' for k, v in fails.items())})" if fails else ""
            await emit(f"已建模 {modeled}/{done}{fb}(已用 {spent // 1000}K)")

        if fails:
            logger.warning("建模失败汇总 project=%s: %s", project_id, fails)
        return RefineResult(
            scanned=len(tables), modeled=modeled, processed=done, budget_hit=budget_hit,
            failures=fails,
        )

    # ── metric_modeling:逐指标 LLM 建模(维度来自数据集,相关来自同卡片),写回 metric 页 ──
    async def _stream_metric_pages(self, project_id: UUID) -> list[Page]:
        out: list[Page] = []
        offset = 0
        while True:
            pages = await self.repo.list_pages(
                project_id, PageFilter(type="metric", limit=self.batch, offset=offset)
            )
            if not pages:
                break
            out.extend(pages)
            offset += len(pages)
            if len(pages) < self.batch:
                break
        return out

    async def _model_one_metric(self, project_id: UUID, page: Page, datasets: dict,
                                related_index: dict) -> dict:
        from app.services.llm.types import ChatMessage, Role
        from app.services.metric_model import apply_metric_model, parse_metric_model

        out = {"modeled": 0, "tokens": 0, "slug": page.slug, "err": None}
        fm = page.frontmatter or {}
        scope, key = fm.get("scope", ""), fm.get("chart_key", "")
        name = fm.get("metric_name") or page.title
        ds_lines = []
        for did in fm.get("dataset_ids") or []:
            ds = datasets.get(str(did))
            if ds:
                ph = ds.get("placeholders") or []
                ds_lines.append(
                    f"- dataSetId {did}({ds.get('set_name','')}):宽表 {ds.get('wide_table')};"
                    f"事实表 {ds.get('fact_tables')};维表 {ds.get('dim_tables')};"
                    f"可用维度(placeholders){ph};\n  定义SQL:{(ds.get('set_sql') or '')[:600]}"
                )
        related = [r for r in related_index.get((scope, key), []) if r != name]
        user = (
            f"指标:{name}\n作用域:{scope}\n分类:{fm.get('category')}\n"
            f"计算口径(measure):{(fm.get('measure') or {}).get('col')}\n"
            f"过滤(chart):{fm.get('filters')}\n\n"
            f"数据集元信息:\n{chr(10).join(ds_lines) or '(无)'}\n\n"
            f"同卡片相关指标:{related or '(无)'}\n\n"
            f"指标页正文(含业务口径):\n{page.body[:1500]}"
            f"{self._hint_block()}"
        )
        sys_prompt = await self.prompts.render(project_id, "metric_modeling", {}, "pipeline")
        try:
            text = await self.llm_complete(
                self.llm_config,
                [ChatMessage(role=Role.system, content=sys_prompt),
                 ChatMessage(role=Role.user, content=user)],
            )
        except Exception as e:  # noqa: BLE001
            out["err"] = f"llm:{e}"
            logger.warning("指标建模 %s LLM 失败: %s", page.slug, e)
            return out
        out["tokens"] = _approx_tokens(sys_prompt) + _approx_tokens(user) + _approx_tokens(text)
        mm = parse_metric_model(text)
        if not mm:
            out["err"] = "parse"
            logger.warning("指标建模 %s 解析失败(非 JSON)", page.slug)
            return out
        new_fm = dict(fm)
        new_fm["metric_model"] = mm
        body = apply_metric_model(page.body, mm)
        try:
            saved = await self.repo.upsert_page(
                Page(project_id=project_id, slug=page.slug, type=page.type,
                     title=page.title, body=body, frontmatter=new_fm),
                editor="refine-agent", reason="metric-modeling",
            )
            if self.vectors is not None and self.embedder is not None:
                from app.services.ingest.steps.helpers import _index_page
                try:
                    await _index_page(self.vectors, self.embedder, project_id, saved)
                except Exception as e:  # noqa: BLE001
                    logger.warning("reindex metric %s failed: %s", page.slug, e)
            out["modeled"] = 1
        except Exception as e:  # noqa: BLE001
            out["err"] = f"persist:{e}"
            logger.warning("指标建模 %s 落库失败: %s", page.slug, e)
        return out

    async def run_metric_modeling(
        self, project_id: UUID, *, budget_tokens: int = 500_000, concurrency: int = 5,
        max_tables: int | None = None, only_slugs: set[str] | None = None,
        focus_hint: str | None = None, on_progress: ProgressCb = None,
    ) -> RefineResult:
        """逐指标 LLM 建模:维度从数据集(metadata_kb.datasets)取,相关从同卡片取,写回 metric 页。

        only_slugs 非空:只建模这些 slug 的指标页(靶向;related_index 仍用全量,保「同卡片相关」完整);focus_hint:重点补足的评测问题。
        """
        if not (self.llm_complete and self.llm_config and self.prompts):
            raise ValueError("run_metric_modeling 需要注入 llm_complete / llm_config / prompts")

        self._focus_hint = focus_hint or ""
        import asyncio

        from app.services.ingest.dataset_meta import fetch_datasets

        async def emit(msg: str) -> None:
            if on_progress:
                await on_progress(msg)

        await emit("列出指标页…")
        pages = await self._stream_metric_pages(project_id)
        # 相关索引:(scope, chart_key) → [指标名];数据集 id 预取
        related_index: dict = {}
        ds_ids: set = set()
        for p in pages:
            fm = p.frontmatter or {}
            related_index.setdefault((fm.get("scope", ""), fm.get("chart_key", "")), []).append(
                fm.get("metric_name") or p.title)
            for d in fm.get("dataset_ids") or []:
                ds_ids.add(str(d))
        await emit(f"预取 {len(ds_ids)} 个数据集元信息…")
        datasets = await fetch_datasets(ds_ids)
        if only_slugs:   # 靶向:只建模指定 slug 的指标(related_index 已按全量建好)
            pages = [p for p in pages if p.slug in only_slugs]
        if max_tables:
            pages = pages[:max_tables]
        conc = max(1, concurrency)
        await emit(f"{len(pages)} 个指标,并发 {conc} 逐指标建模(预算 {budget_tokens // 1000}K)…")

        spent = modeled = done = 0
        budget_hit = False
        fails: dict[str, int] = {}
        i = 0
        while i < len(pages):
            if spent >= budget_tokens:
                budget_hit = True
                await emit(f"预算用尽,停在 {done}/{len(pages)}")
                break
            batch = pages[i:i + conc]
            results = await asyncio.gather(
                *[self._model_one_metric(project_id, p, datasets, related_index) for p in batch],
                return_exceptions=True,
            )
            for r in results:
                done += 1
                if isinstance(r, Exception):
                    fails["exception"] = fails.get("exception", 0) + 1
                    continue
                spent += r["tokens"]
                modeled += r["modeled"]
                if r.get("err"):
                    fails[r["err"].split(":", 1)[0]] = fails.get(r["err"].split(":", 1)[0], 0) + 1
            i += conc
            await emit(f"已建模 {modeled}/{done}(已用 {spent // 1000}K)")

        if fails:
            logger.warning("指标建模失败汇总 project=%s: %s", project_id, fails)
        return RefineResult(scanned=len(pages), modeled=modeled, processed=done,
                            budget_hit=budget_hit, failures=fails)
