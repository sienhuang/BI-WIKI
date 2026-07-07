"""Step 共用的纯能力函数(从旧 pipeline.py 平移,逻辑零变化)。

放这里而非 pipeline.py,是为了让各 step 模块能复用又不与驱动器形成导入环。
`_index_page` 仍由 pipeline.py 重导出,保持 `from ...pipeline import _index_page` 的旧调用可用。
"""

from __future__ import annotations

from uuid import UUID

from app.config import get_settings
from app.domain.models import Page
from app.infra.vectors.base import ChunkVector, VectorStore
from app.services.chunk import chunk_markdown
from app.services.embedding import EmbeddingProvider
from app.services.ingest.context import ProgressCb, emit
from app.services.ingest.parser import ParsedFile, parse_file_blocks, parse_review_blocks
from app.services.ingest.prompt_registry import render_template
from app.services.llm.types import ChatMessage, LLMConfig, Role

_ENRICH_HEADING = "## 业务理解(AI 补充)"


async def _index_page(
    vectors: VectorStore, embedder: EmbeddingProvider, project_id: UUID, page: Page
) -> None:
    """把一页分块、embedding、写入向量库(覆盖式)。"""
    s = get_settings()
    chunks = chunk_markdown(
        page.body, max_chars=s.ingest_chunk_max_chars, min_chars=s.ingest_chunk_min_chars
    )
    if not chunks:
        return
    # 每块带上标题与所属 heading,提升可检索性
    texts = [f"{page.title}\n{c.heading}\n{c.text}".strip() for c in chunks]
    vecs = await embedder.embed(texts)
    w = page.weight if page.weight is not None else 1.0  # 页重要度带进向量库,检索时折进分数
    cvs = [
        ChunkVector(chunk_index=c.index, heading=c.heading, text=c.text, vector=v, weight=w)
        for c, v in zip(chunks, vecs)
    ]
    await vectors.upsert_chunks(str(project_id), str(page.id), cvs)


async def _find_duplicate(vectors, embedder, project_id, f, self_id):
    """对一个待写入页做向量判重,返回最相似的「其他页」命中(VectorHit)或 None。"""
    text = f"{f.title}\n{f.body}".strip()
    if not text:
        return None
    vec = (await embedder.embed([text]))[0]
    hits = await vectors.search(str(project_id), vec, top_k=5)
    for h in hits:
        if h.page_id == self_id:
            continue
        return h  # hits 已按相似度降序,第一个「不同页」即最相似
    return None


async def _enrich_table_pages(
    llm_complete,
    llm_config: LLMConfig,
    sys_prompt: str,
    user_template: str,
    files: list[ParsedFile],
    on_progress: ProgressCb | None,
) -> tuple[list[ParsedFile], int]:
    """对确定性渲染出的表页逐张做 LLM 富化:在事实正文后追加「业务理解」小节。

    增量、只增不减:富化失败/为空都不影响已渲染的事实页(保底就是完整 schema)。
    sys_prompt / user_template 均由调用方经 PromptRegistry 解析后传入;user_template 含
    {body} 占位,这里逐表填充。返回 (更新后的 files, 富化字符数近似)。
    """
    enrich_chars = 0
    out: list[ParsedFile] = []
    for i, f in enumerate(files, 1):
        section = ""
        try:
            extra = await llm_complete(
                llm_config,
                [
                    ChatMessage(role=Role.system, content=sys_prompt),
                    ChatMessage(role=Role.user, content=render_template(user_template, {"body": f.body})),
                ],
            )
            section = (extra or "").strip()
            enrich_chars += len(sys_prompt) + len(f.body) + len(section)
        except Exception as e:  # noqa: BLE001 - 富化是增量步骤,失败不应中断 ingest
            await emit(on_progress, f"富化 {f.slug} 失败(保留事实页):{e}")
        if section:
            f = f.model_copy(update={"body": f"{f.body}\n\n{_ENRICH_HEADING}\n\n{section}"})
        out.append(f)
        if i % 10 == 0:
            await emit(on_progress, f"富化进度 {i}/{len(files)}…")
    return out, enrich_chars


def _table_pages_digest(files: list[ParsedFile], max_tables: int = 40) -> str:
    """把一批表实体页压成紧凑摘要(全名/分层/列数 + 业务理解首段),喂给知识抽取。"""
    lines: list[str] = []
    for f in files[:max_tables]:
        fm = f.frontmatter
        head = f"- [[{f.slug}]] {f.title} | 分层:{fm.get('layer', '?')} | {fm.get('column_count', '?')}列"
        idx = f.body.find(_ENRICH_HEADING)
        if idx >= 0:
            seg = f.body[idx + len(_ENRICH_HEADING):].strip()[:300].replace("\n", " ")
            if seg:
                head += f"\n  业务理解:{seg}"
        lines.append(head)
    if len(files) > max_tables:
        lines.append(f"…(还有 {len(files) - max_tables} 张表略)")
    return "\n".join(lines)


async def _extract_table_knowledge(
    llm_complete,
    llm_config: LLMConfig,
    sys_prompt: str,
    user_template: str,
    files: list[ParsedFile],
    on_progress: ProgressCb | None,
) -> tuple[list[ParsedFile], list, int]:
    """从一批表实体页里识别跨表知识(concept/finding/methodology/synthesis)。

    表的 entity 页已确定性渲染好,这里只**额外**产出抽象知识页,用 [[库.表]] 反链回去。
    sys_prompt / user_template 均由调用方经 PromptRegistry 解析后传入;user_template 含
    {digest} 占位,这里填充。
    返回 (额外的知识页, 审阅项, 消耗字符数)。失败/无产出都安全降级为空。
    """
    if not files:
        return [], [], 0
    digest = _table_pages_digest(files)
    user = render_template(user_template, {"digest": digest})
    try:
        out = await llm_complete(
            llm_config,
            [
                ChatMessage(role=Role.system, content=sys_prompt),
                ChatMessage(role=Role.user, content=user),
            ],
        )
    except Exception as e:  # noqa: BLE001 - 知识抽取是增量步骤,失败不应中断 ingest
        await emit(on_progress, f"跨表知识抽取失败(跳过):{e}")
        return [], [], 0
    # 兜底:即便模型不听话生成了 entity,也丢弃(表实体由确定性渲染负责,避免重复/幻觉)
    extra = [f for f in parse_file_blocks(out) if f.type != "entity"]
    reviews = parse_review_blocks(out)
    return extra, reviews, len(sys_prompt) + len(user) + len(out or "")
