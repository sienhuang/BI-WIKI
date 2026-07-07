"""动态 Ingest Pipeline 的流转载体与服务句柄。

- `Services`:把 repo/store/vectors/embedder/llm 等能力收口,步骤不再各自一长串参数。
- `IngestContext`:贯穿所有步骤的可变上下文,步骤只通过它通信(读写字段)。
- `WrittenPage` / `IngestResult`:ingest 结果模型(从旧 pipeline.py 平移,保持字段不变)。

本模块只描述「数据载体」,不含编排逻辑(编排在 pipeline.py 的驱动器里)。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Awaitable, Callable
from uuid import UUID

from pydantic import BaseModel

from app.domain.models import Page, Project, Source
from app.infra.storage.base import ObjectStore
from app.infra.vectors.base import VectorStore
from app.services.embedding import EmbeddingProvider
from app.services.ingest.parser import ParsedFile
from app.services.llm.types import ChatMessage, LLMConfig

# (config, messages) -> 完整文本
LlmComplete = Callable[[LLMConfig, list[ChatMessage]], Awaitable[str]]
# 进度回调:接收一句人类可读的状态文本
ProgressCb = Callable[[str], Awaitable[None]]


async def emit(cb: ProgressCb | None, msg: str) -> None:
    """安全地发一条进度文本(回调未配置则忽略)。"""
    if cb is not None:
        await cb(msg)


class WrittenPage(BaseModel):
    slug: str
    type: str   # entity|concept|source|query|...
    title: str


class IngestResult(BaseModel):
    source_id: UUID
    source_filename: str  # 源文件名,前端直接展示(免去用 source_id 反查)
    written_slugs: list[str]            # 仅 slug(向后兼容)
    written_pages: list[WrittenPage]    # 带类型/标题的完整页面信息
    page_count: int
    review_count: int
    merged_count: int = 0               # 自动合并掉的重复页数(M10-2)
    analysis_chars: int
    llm_chars: int = 0                  # 本次 LLM 用量近似(分析+生成字符数,M10-4 计量)


@dataclass
class Services:
    """步骤从这里取能力(依赖注入)。LLM 用提供者注入,便于测试 mock。"""

    repo: "WikiRepository"
    store: ObjectStore
    llm_complete: LlmComplete
    llm_config: LLMConfig
    embedder: EmbeddingProvider | None = None
    vectors: VectorStore | None = None
    prompts: "PromptRegistry | None" = None   # prompt 解析(DB 覆盖 → 代码兜底)


@dataclass
class IngestContext:
    """贯穿所有步骤的可变上下文。步骤读写本对象的字段来通信。"""

    # ── 标识 ──
    project: Project
    source: Source
    svc: Services

    # ── 运行时旋钮(来自 ingest_source 入参;recipe step cfg 缺省时回退到这里,保持现行为)──
    max_source_chars: int = 60_000
    dedup: bool = True
    dedup_high: float = 0.92
    dedup_mid: float = 0.82
    enrich_tables: bool = True
    extract_knowledge: bool = True

    # ── 流转数据(步骤逐步填充)──
    raw_bytes: bytes | None = None
    text: str | None = None
    route: str | None = None                       # classify 写入:走哪个 recipe
    analysis: str = ""                             # analyze 写入(document 路)
    generation: str = ""                          # generate 写入(document 路)
    files: list[ParsedFile] = field(default_factory=list)
    reviews: list = field(default_factory=list)    # parse / knowledge 产出的 review draft
    written: list[str] = field(default_factory=list)
    written_pages: list[WrittenPage] = field(default_factory=list)
    merged_count: int = 0

    # ── 观测 ──
    metrics: dict[str, float] = field(default_factory=dict)   # analysis_chars / llm_chars / ...
    progress: ProgressCb | None = None

    async def emit(self, msg: str) -> None:
        await emit(self.progress, msg)

    async def render_prompt(self, key: str, vars: dict) -> str:
        """解析 ingest(category=pipeline)prompt(DB 覆盖 → 代码兜底)。svc.prompts 未配时走代码内置常量。"""
        if self.svc.prompts is not None:
            return await self.svc.prompts.render(self.project.id, key, vars, "pipeline")
        from app.services.ingest.prompt_registry import render_default
        return render_default("pipeline", key, vars)

    def add_metric(self, key: str, delta: float) -> None:
        self.metrics[key] = self.metrics.get(key, 0) + delta

    @property
    def can_dedup(self) -> bool:
        return self.dedup and self.svc.embedder is not None and self.svc.vectors is not None

    def to_result(self) -> IngestResult:
        return IngestResult(
            source_id=self.source.id,
            source_filename=self.source.filename,
            written_slugs=self.written,
            written_pages=self.written_pages,
            page_count=len(self.written),
            review_count=len(self.reviews),
            merged_count=self.merged_count,
            analysis_chars=int(self.metrics.get("analysis_chars", 0)),
            llm_chars=int(self.metrics.get("llm_chars", 0)),
        )


# 延迟引用,避免与 repository 形成导入环
from app.domain.repository import WikiRepository  # noqa: E402,F401
from app.services.ingest.prompt_registry import PromptRegistry  # noqa: E402,F401
