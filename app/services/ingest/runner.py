"""IngestJobRunner —— 进程内异步任务执行器。

schedule():建 Job 行(pending)→ 起一个 asyncio 后台任务跑管线 → 立即返回 Job。
后台任务把状态更新到 DB(running → done/error)+ 进度文本,前端轮询 GET /jobs/{id} 即可。

局限(M5.5):任务跑在本进程内存里,进程重启会丢失在途任务(残留 running)。
持久、可多 worker 的队列(arq/Redis 等)留到后续里程碑。
"""

from __future__ import annotations

import asyncio
import logging
from typing import Callable
from uuid import UUID

from app.domain.models import Job, JobStatus
from app.domain.repository import WikiRepository
from app.infra.storage.base import ObjectStore
from app.infra.vectors.base import VectorStore
from app.services.embedding import EmbeddingProvider
from app.services.ingest.pipeline import LlmComplete, ingest_source
from app.services.llm.client import complete as default_complete
from app.services.llm.client import config_from_settings
from app.services.llm.types import LLMConfig

logger = logging.getLogger(__name__)


def friendly_error(raw: str) -> str:
    """把底层异常翻译成对用户可操作的提示。

    识别常见失败模式(LLM 网关 token 失效、CLI 未安装、超时…)给出可读建议;
    未知错误回退原文。供 job.error 展示给前端用。
    """
    low = raw.lower()
    # LLM 网关 token 失效:aimana / MOA checktoken 拒绝(code=105 / 401)
    if (
        "checktoken" in low
        or "token校验失败" in raw
        or "code=105" in raw
        or ("401" in raw and "moa" in low)
    ):
        return (
            "LLM 网关认证失败:aimana 的 MOA token 已失效。"
            "请刷新 aimana 登录态(重新获取 token)后重试本次导入。"
        )
    # CLI 命令不存在 / 未安装
    if "no such file" in low or "filenotfounderror" in low or "command not found" in low:
        return "未找到 LLM CLI 命令。请检查 .env 的 LLM_CLI_COMMAND 配置及该命令是否已安装。"
    # 调用超时
    if "timeout" in low or "timed out" in low:
        return "LLM 调用超时,请稍后重试;若持续失败请检查网关/网络可用性。"
    return raw


class IngestJobRunner:
    def __init__(
        self,
        *,
        repo: WikiRepository,
        store: ObjectStore,
        # 用「提供者」而非直接值,使每次运行都取最新(测试可在 app.state 动态注入 fake)
        llm_complete_provider: Callable[[], LlmComplete] = lambda: default_complete,
        llm_config_provider: Callable[[], LLMConfig] = config_from_settings,
        max_source_chars: int = 60_000,
        embedder: EmbeddingProvider | None = None,
        vectors: VectorStore | None = None,
        dedup_high: float = 0.92,
        dedup_mid: float = 0.82,
        max_concurrent: int = 10,
        enrich_tables: bool = True,
        extract_knowledge: bool = True,
    ):
        self._repo = repo
        self._store = store
        self._llm_complete_provider = llm_complete_provider
        self._llm_config_provider = llm_config_provider
        self._max = max_source_chars
        self._embedder = embedder
        self._vectors = vectors
        self._dedup_high = dedup_high
        self._dedup_mid = dedup_mid
        self._enrich_tables = enrich_tables  # 表 JSON 是否做 LLM 业务富化
        self._extract_knowledge = extract_knowledge  # 是否从表识别跨表知识页
        self.max_concurrent = max_concurrent  # 同时在途 ingest 任务上限
        self._tasks: set[asyncio.Task] = set()  # 持有引用,防止任务被 GC

    def active_count(self) -> int:
        """当前在途(尚未完成)的 ingest 任务数。"""
        return len(self._tasks)

    def has_capacity(self) -> bool:
        """在途任务是否还没到上限(未到则可继续 schedule)。"""
        return len(self._tasks) < self.max_concurrent

    async def schedule(self, project_id: UUID, source_id: UUID) -> Job:
        job = await self._repo.create_job(
            Job(project_id=project_id, type="ingest", payload={"source_id": str(source_id)})
        )
        task = asyncio.create_task(self._run(job.id, project_id, source_id))
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)
        return job

    async def _run(self, job_id: UUID, project_id: UUID, source_id: UUID) -> None:
        await self._repo.update_job(job_id, status=JobStatus.running, detail="开始…")

        async def progress(msg: str) -> None:
            await self._repo.update_job(job_id, detail=msg)

        try:
            result = await ingest_source(
                repo=self._repo,
                store=self._store,
                llm_config=self._llm_config_provider(),
                project_id=project_id,
                source_id=source_id,
                llm_complete=self._llm_complete_provider(),
                max_source_chars=self._max,
                on_progress=progress,
                embedder=self._embedder,
                vectors=self._vectors,
                dedup_high=self._dedup_high,
                dedup_mid=self._dedup_mid,
                enrich_tables=self._enrich_tables,
                extract_knowledge=self._extract_knowledge,
            )
            # 配额计量:把本次 LLM 用量记到项目拥有者名下(M10-4)
            project = await self._repo.get_project(project_id)
            if project is not None and project.owner_uid:
                await self._repo.add_llm_chars(project.owner_uid, result.llm_chars)

            # 标记来源已导入(前端据此显示「已导入」)
            await self._repo.mark_source_ingested(project_id, source_id)

            await self._repo.update_job(
                job_id,
                status=JobStatus.done,
                detail="完成",
                result=result.model_dump(mode="json"),
            )
        except Exception as e:  # noqa: BLE001 - 任务边界,任何失败都要记进 job
            raw = str(e)
            # 完整堆栈 + 上下文进日志(日志文件/控制台),供运维排查
            logger.exception(
                "ingest job 失败 job_id=%s project=%s source=%s: %s",
                job_id,
                project_id,
                source_id,
                raw,
            )
            # 友好提示进 job.error,前端轮询直接展示;翻译过的附原始错误便于排查
            friendly = friendly_error(raw)
            msg = friendly if friendly == raw else f"{friendly}\n\n原始错误:{raw}"
            await self._repo.update_job(job_id, status=JobStatus.error, detail="失败", error=msg)
