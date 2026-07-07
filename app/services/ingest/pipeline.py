"""动态 Ingest Pipeline —— 编排驱动器。

`ingest_source` 瘦成驱动器:构建 IngestContext + Services → 按 recipe 顺序跑 step。
具体处理逻辑全在 `steps/*`,流程顺序在 `recipe.py`(数据),取源/抽取/分析/生成/渲染/落库
都是可替换的 step。本文件只负责编排 + 错误策略 + 结果汇总。

向后兼容:`ingest_source` 签名不变(runner / 测试照旧调用);`_index_page`、`IngestResult`、
`LlmComplete` 等从这里重导出,旧 `from app.services.ingest.pipeline import X` 仍可用。
"""

from __future__ import annotations

from uuid import UUID

# ── 触发 step 注册(导入 steps 包即把全部内置 step 注册进 STEP_REGISTRY)──
import app.services.ingest.steps  # noqa: F401
from app.domain.repository import WikiRepository
from app.infra.storage.base import ObjectStore
from app.infra.vectors.base import VectorStore
from app.services.embedding import EmbeddingProvider
from app.services.ingest.context import (
    IngestContext,
    IngestResult,
    LlmComplete,
    ProgressCb,
    Services,
    WrittenPage,
)
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.ingest.recipe import DEFAULT_ROUTE, Recipe, resolve_recipe
from app.services.ingest.steps.base import get_step, run_step_guarded
# 重导出:保持 `from app.services.ingest.pipeline import _index_page` 等旧调用可用。
from app.services.ingest.steps.helpers import _find_duplicate, _index_page  # noqa: F401
from app.services.llm.client import complete as default_complete
from app.services.llm.types import LLMConfig

__all__ = [
    "ingest_source",
    "IngestResult",
    "WrittenPage",
    "LlmComplete",
    "ProgressCb",
    "_index_page",
    "_find_duplicate",
]


async def _resolve_recipe(repo: WikiRepository, project_id: UUID, name: str) -> Recipe:
    """解析 recipe:项目/全局 active(DB)→ 代码内置默认。DB spec 无 steps 时回退兜底。"""
    db = await repo.get_recipe(project_id, name)
    if db is not None:
        steps = (db.spec or {}).get("steps")
        if isinstance(steps, list) and steps:
            return Recipe(name=name, steps=steps)
    return resolve_recipe(name)


async def ingest_source(
    *,
    repo: WikiRepository,
    store: ObjectStore,
    llm_config: LLMConfig,
    project_id: UUID,
    source_id: UUID,
    llm_complete: LlmComplete = default_complete,
    max_source_chars: int = 60_000,
    on_progress: ProgressCb | None = None,
    embedder: EmbeddingProvider | None = None,
    vectors: VectorStore | None = None,
    dedup: bool = True,
    dedup_high: float = 0.92,
    dedup_mid: float = 0.82,
    enrich_tables: bool = True,
    extract_knowledge: bool = True,
) -> IngestResult:
    project = await repo.get_project(project_id)
    if project is None:
        raise ValueError("project not found")
    source = await repo.get_source(project_id, source_id)
    if source is None:
        raise ValueError("source not found")

    svc = Services(
        repo=repo,
        store=store,
        llm_complete=llm_complete,
        llm_config=llm_config,
        embedder=embedder,
        vectors=vectors,
        prompts=PromptRegistry(repo),   # prompt 解析:项目 active → 全局 → 代码兜底
    )
    ctx = IngestContext(
        project=project,
        source=source,
        svc=svc,
        max_source_chars=max_source_chars,
        dedup=dedup,
        dedup_high=dedup_high,
        dedup_mid=dedup_mid,
        enrich_tables=enrich_tables,
        extract_knowledge=extract_knowledge,
        progress=on_progress,
    )

    # 驱动器:初始用 DEFAULT_ROUTE(document,以 extract+classify 开头);
    # classify 写 ctx.route 后,若与当前 recipe 不符则切到对应 recipe,从 classify 之后续跑。
    recipe = await _resolve_recipe(repo, project_id, DEFAULT_ROUTE)
    i = 0
    while i < len(recipe.steps):
        step_cfg = recipe.steps[i]
        s = get_step(step_cfg["use"])
        await run_step_guarded(s, ctx, step_cfg)

        if ctx.route and ctx.route != recipe.name:
            recipe = await _resolve_recipe(repo, project_id, ctx.route)
            names = [c["use"] for c in recipe.steps]
            # 从新 recipe 的 classify 之后续跑(共享前缀 extract+classify 不重复执行)
            i = names.index("classify") + 1 if "classify" in names else 0
            ctx.route = recipe.name  # 标记已对齐,避免下一轮重复切换
            continue
        i += 1

    return ctx.to_result()
