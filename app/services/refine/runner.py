"""RefineJobRunner —— 二次提炼的进程内异步执行器(app 内薄壳)。

与 `IngestJobRunner` 同构:schedule() 建 Job(pending)→ 起后台任务跑 RefineAgent → 立即返回 Job;
状态/进度写回 DB,前端轮询 GET /jobs/{id}。薄壳只负责"异步 + 落 job",真正逻辑在 RefineAgent。
将来拆独立进程时丢掉本薄壳、保留 RefineAgent 即可。
"""

from __future__ import annotations

import asyncio
import logging
from uuid import UUID

from app.domain.models import Job, JobStatus
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.ingest.runner import friendly_error
from app.services.llm.client import complete as default_complete
from app.services.llm.client import config_from_settings
from app.services.refine.agent import RefineAgent

logger = logging.getLogger(__name__)


class RefineJobRunner:
    def __init__(
        self, *, repo, vectors=None, embedder=None,
        refine_budget_tokens: int = 500_000_000, refine_concurrency: int = 5,
        llm_complete_provider=None,
    ):
        self._repo = repo
        self._vectors = vectors
        self._embedder = embedder
        self._budget = refine_budget_tokens
        self._concurrency = refine_concurrency
        # 动态取 llm_complete(与 eval/ingest runner 一致),便于测试注入 fake;缺省用默认。
        self._llm_provider = llm_complete_provider or (lambda: default_complete)
        self._tasks: set[asyncio.Task] = set()

    def active_count(self) -> int:
        return len(self._tasks)

    async def schedule(
        self, project_id: UUID, mode: str = "governance", limit: int = 0,
        only_slugs: list[str] | None = None, focus_hint: str | None = None,
    ) -> Job:
        job = await self._repo.create_job(
            Job(
                project_id=project_id, type="refine",
                payload={
                    "mode": mode, "limit": limit,
                    "slugs": list(only_slugs or []), "focus_hint": focus_hint or "",
                },
            )
        )
        task = asyncio.create_task(
            self._run(job.id, project_id, mode, limit, only_slugs, focus_hint)
        )
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)
        return job

    async def _run(
        self, job_id: UUID, project_id: UUID, mode: str, limit: int = 0,
        only_slugs: list[str] | None = None, focus_hint: str | None = None,
    ) -> None:
        await self._repo.update_job(job_id, status=JobStatus.running, detail="开始…")

        async def progress(msg: str) -> None:
            await self._repo.update_job(job_id, detail=msg)

        slugs = set(only_slugs) if only_slugs else None
        try:
            agent = RefineAgent(
                repo=self._repo, vectors=self._vectors, embedder=self._embedder,
                llm_complete=self._llm_provider(), llm_config=config_from_settings(),
                prompts=PromptRegistry(self._repo),
            )
            if mode == "governance":
                result = await agent.run_governance(project_id, on_progress=progress)
            elif mode == "refine":
                result = await agent.run_refine(
                    project_id, budget_tokens=self._budget,
                    concurrency=self._concurrency, max_clusters=limit or None,
                    only_slugs=slugs, focus_hint=focus_hint, on_progress=progress,
                )
            elif mode == "modeling":
                result = await agent.run_modeling(
                    project_id, budget_tokens=self._budget,
                    concurrency=self._concurrency, max_tables=limit or None,
                    only_slugs=slugs, focus_hint=focus_hint, on_progress=progress,
                )
            elif mode == "metric_modeling":
                result = await agent.run_metric_modeling(
                    project_id, budget_tokens=self._budget,
                    concurrency=self._concurrency, max_tables=limit or None,
                    only_slugs=slugs, focus_hint=focus_hint, on_progress=progress,
                )
            else:
                raise ValueError(
                    f"未知 refine 模式: {mode}(支持 governance | refine | modeling | metric_modeling)"
                )
            if mode in ("modeling", "metric_modeling"):
                tail = "(⚠️预算用尽,未覆盖全部)" if result.budget_hit else "(全部)"
                fb = ""
                if result.failures:
                    fb = " | 失败 " + ", ".join(f"{k}:{v}" for k, v in result.failures.items())
                detail = (
                    f"完成:建模 {result.modeled} 张 / 处理 {result.processed} / 共 {result.scanned}{tail}{fb}"
                )
            else:
                detail = (
                    f"完成:{len(result.findings)} finding / {result.reviews} review"
                    f" / 回写 {result.backfed} 表(扫描 {result.scanned})"
                )
            await self._repo.update_job(
                job_id, status=JobStatus.done, detail=detail,
                result={
                    "findings": result.findings, "reviews": result.reviews,
                    "scanned": result.scanned, "backfed": result.backfed, "modeled": result.modeled,
                    "processed": result.processed, "budget_hit": result.budget_hit,
                },
            )
        except Exception as e:  # noqa: BLE001 - 任务边界,任何失败都记进 job
            raw = str(e)
            logger.exception("refine job 失败 job_id=%s project=%s: %s", job_id, project_id, raw)
            await self._repo.update_job(
                job_id, status=JobStatus.error, detail="失败", error=friendly_error(raw)
            )
