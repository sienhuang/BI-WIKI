"""评估编排:跑全套评测集 → 回答 → 裁判打分 → 落库聚合。

run_evaluation:核心循环(纯函数式,便于用 mock 测)。
EvalRunner:异步任务包装(仿 IngestJobRunner),手动触发 / 定时器都用它,fire-and-forget。
"""

from __future__ import annotations

import asyncio
import logging
from typing import Awaitable, Callable
from uuid import UUID

from app.infra.vectors.base import VectorStore
from app.services.chat import answer_once
from app.services.embedding import EmbeddingProvider
from app.services.eval.judge import judge_answer, judge_recall
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.eval.models import EvalItem, EvalResult, EvalRun
from app.services.eval.store import EvalStore
from app.services.llm.client import complete as default_complete
from app.services.llm.client import config_from_settings
from app.services.llm.types import ChatMessage, LLMConfig

logger = logging.getLogger("biwiki.eval")

LlmComplete = Callable[[LLMConfig, list[ChatMessage]], Awaitable[str]]
ProgressCb = Callable[[int, int], Awaitable[None]] | None


async def run_evaluation(
    *,
    store: EvalStore,
    repo,
    vectors: VectorStore,
    embedder: EmbeddingProvider,
    llm_config: LLMConfig,
    project_id: UUID,
    run_id: UUID,
    items: list[EvalItem],
    llm_complete: LlmComplete = default_complete,
    on_progress: ProgressCb = None,
) -> float | None:
    """对 items 逐题回答+打分,逐条落库,最后聚合 avg 写回 run。返回 avg_score。"""
    await store.update_run(run_id, status="running")
    prompts = PromptRegistry(repo)   # 裁判 prompt 走 DB(category='eval'),可在线改
    scores: list[float] = []
    recalls: list[bool] = []                  # 有金标的题:是否命中(hit@k)
    by_folder: dict[str, list[float]] = {}    # 文件夹名 → 分数列表
    recall_by_folder: dict[str, list[bool]] = {}
    total = len(items)
    for i, it in enumerate(items, 1):
        # 1) 走线上同款问答链路拿回答(不落库消息)
        try:
            answer, refs = await answer_once(
                repo=repo, vectors=vectors, embedder=embedder, llm_config=llm_config,
                project_id=project_id, query=it.question, llm_complete=llm_complete,
            )
        except Exception as e:  # noqa: BLE001 - 单题失败不该中断整轮
            answer, refs = "", []
            score, reason = None, f"回答失败:{e}"
        else:
            # 2) 裁判打分
            score, reason = await judge_answer(
                llm_complete, llm_config,
                question=it.question, answer=answer,
                reference=it.reference_answer, refs=refs,
                prompts=prompts, project_id=project_id,
            )
        # 3) 召回判定:通配符(glob)命中 或 自然语言(LLM)满足。无标准 → None,不计。
        recall_hit = await judge_recall(
            llm_complete, llm_config,
            expected_slugs=it.expected_slugs, recall_goal=it.recall_goal, refs=refs,
            prompts=prompts, project_id=project_id,
        )
        await store.add_result(EvalResult(
            run_id=run_id, item_id=it.id, question=it.question, folder=it.folder_name,
            reference_answer=it.reference_answer, answer=answer,
            score=score, recall_hit=recall_hit, reason=reason, refs=refs,
        ))
        fname = it.folder_name or "默认"
        if score is not None:
            scores.append(score)
            by_folder.setdefault(fname, []).append(score)
        if recall_hit is not None:
            recalls.append(recall_hit)
            recall_by_folder.setdefault(fname, []).append(recall_hit)
        if on_progress is not None:
            await on_progress(i, total)
    avg = round(sum(scores) / len(scores), 2) if scores else None
    recall_rate = round(sum(recalls) / len(recalls), 4) if recalls else None
    folder_scores: dict[str, dict] = {
        name: {"avg": round(sum(v) / len(v), 2), "count": len(v)} for name, v in by_folder.items()
    }
    # 把召回率并进各文件夹明细(可能有的文件夹只有金标、没成功打分,反之亦然)
    for name, v in recall_by_folder.items():
        folder_scores.setdefault(name, {})
        folder_scores[name]["recall"] = round(sum(v) / len(v), 4)
        folder_scores[name]["recall_count"] = len(v)
    await store.update_run(
        run_id, status="done", item_count=total, avg_score=avg, recall_rate=recall_rate,
        folder_scores=folder_scores, finished=True,
    )
    return avg


class EvalRunner:
    """进程内异步评测执行器。schedule() 建 run 行并起后台任务,立即返回 run。"""

    def __init__(
        self,
        *,
        store: EvalStore,
        repo,
        vectors: VectorStore,
        embedder: EmbeddingProvider,
        llm_complete_provider: Callable[[], LlmComplete] = lambda: default_complete,
        llm_config_provider: Callable[[], LLMConfig] = config_from_settings,
        max_concurrent: int = 2,
    ):
        self._store = store
        self._repo = repo
        self._vectors = vectors
        self._embedder = embedder
        self._llm_complete_provider = llm_complete_provider
        self._llm_config_provider = llm_config_provider
        self.max_concurrent = max_concurrent
        self._tasks: set[asyncio.Task] = set()

    def active_count(self) -> int:
        return len(self._tasks)

    def has_capacity(self) -> bool:
        return len(self._tasks) < self.max_concurrent

    async def schedule(
        self, project_id: UUID, *, trigger: str = "manual", note: str = "",
        folder_id: UUID | None = None,
    ) -> EvalRun:
        items = await self._store.list_items(project_id, only_enabled=True, folder_id=folder_id)
        cfg = self._llm_config_provider()
        run = EvalRun(
            project_id=project_id, folder_id=folder_id, status="pending", trigger=trigger, note=note,
            model=getattr(cfg, "model", None), item_count=len(items),
        )
        await self._store.create_run(run)
        if not items:
            await self._store.update_run(run.id, status="done", item_count=0, finished=True)
            return run
        task = asyncio.create_task(self._run(run.id, project_id, items, cfg))
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)
        return run

    async def _run(self, run_id: UUID, project_id: UUID, items: list[EvalItem], cfg: LLMConfig) -> None:
        try:
            avg = await run_evaluation(
                store=self._store, repo=self._repo, vectors=self._vectors, embedder=self._embedder,
                llm_config=cfg, project_id=project_id, run_id=run_id, items=items,
                llm_complete=self._llm_complete_provider(),
            )
            logger.info("eval run %s 完成:%d 题,avg=%s", run_id, len(items), avg)
        except Exception as e:  # noqa: BLE001 - 任务边界
            logger.error("eval run %s 失败:%s", run_id, e)
            await self._store.update_run(run_id, status="error", error=str(e), finished=True)
