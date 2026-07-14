"""FastAPI 应用本体。

设计要点:
  - create_app() 工厂模式:测试时可用不同配置造多个 app 实例,不依赖全局。
  - lifespan 钩子:启动/关闭时的初始化与清理(M1 起在这里建 DB 连接池、起 worker)。
  - CORS 中间件:前后端分离的必备项。
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.infra.db.base import init_db, make_engine, make_session_factory
from app.infra.logger import setup_logging
from app.infra.otel import instrument_db, setup_tracing
from app.infra.repo_sql import SqlWikiRepository
from app.infra.storage.factory import get_object_store
from app.infra.storage.s3 import S3ObjectStore
from app.infra.vectors.milvus import MilvusVectorStore
from app.services.auth.factory import get_auth_provider
from app.services.embedding import get_embedder
from app.services.ingest.runner import IngestJobRunner

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # ── 启动 ── 先初始化日志,再建 DB 引擎/会话工厂、建表,挂到 app.state
    settings = get_settings()
    setup_logging()
    logger.info("%s starting (debug=%s)", settings.app_name, settings.debug)
    engine = make_engine(settings.database_url)
    instrument_db(engine)          # 可观测:插桩 SQLAlchemy(otel 关则 no-op)
    await init_db(engine)
    session_factory = make_session_factory(engine)
    app.state.engine = engine
    app.state.session_factory = session_factory
    app.state.repo = SqlWikiRepository(session_factory)
    app.state.store = get_object_store(settings)
    if isinstance(app.state.store, S3ObjectStore):
        try:
            await app.state.store.ensure_bucket()
        except Exception as e:  # noqa: BLE001 - 桶检查失败不应阻断启动
            logger.warning("S3 bucket 检查失败: %s", e)
    logger.info("storage=%s", settings.storage_backend)
    app.state.auth_provider = get_auth_provider(settings)
    logger.info("auth_mode=%s", settings.auth_mode)

    # Embedding(本地模型加载一次)+ 向量库(集合名带维度,避免换模型撞车)
    embedder = get_embedder(
        settings.embedding_provider,
        settings.embedding_model,
        base_url=settings.embedding_base_url,
        api_key=settings.embedding_api_key,
        dim=settings.embedding_dim,
    )
    app.state.embedder = embedder
    app.state.vectors = MilvusVectorStore(
        settings.milvus_uri, f"{settings.milvus_collection}_{embedder.dim}", embedder.dim
    )
    logger.info("embedder=%s dim=%s", settings.embedding_model, embedder.dim)

    app.state.job_runner = IngestJobRunner(
        repo=app.state.repo,
        store=app.state.store,
        max_source_chars=settings.ingest_max_source_chars,
        embedder=app.state.embedder,
        vectors=app.state.vectors,
        dedup_high=settings.ingest_dedup_high,
        dedup_mid=settings.ingest_dedup_mid,
        max_concurrent=settings.ingest_max_concurrent,
    )
    # 知识库二次提炼执行器(P1 治理扫描;复用同一 repo/vectors/embedder)
    from app.services.refine.runner import RefineJobRunner

    app.state.refine_runner = RefineJobRunner(
        repo=app.state.repo, vectors=app.state.vectors, embedder=app.state.embedder,
        refine_budget_tokens=settings.refine_budget_tokens,
        refine_concurrency=settings.refine_concurrency,
    )
    logger.info("db ready: %s", settings.database_url)

    # 定时导入(扫「扫描源」前缀,复制进主存储再 ingest)
    from app.services.scheduled_import import ScheduledImporter

    # 扫描源:可独立配置后端与本地目录(主 local + 扫 s3,或扫外部本地文件夹)。
    scan_backend = settings.scan_storage_backend or settings.storage_backend
    scan_local_root = settings.scan_storage_root or settings.storage_root
    scan_store = get_object_store(settings, backend=scan_backend, local_root=scan_local_root)
    if isinstance(scan_store, S3ObjectStore):
        try:
            await scan_store.ensure_bucket()
        except Exception as e:  # noqa: BLE001
            logger.warning("扫描源 S3 bucket 检查失败: %s", e)
    app.state.scan_store = scan_store

    importer = ScheduledImporter(
        app.state.repo, scan_store, app.state.store, app.state.job_runner,
        check_interval_s=settings.scheduled_import_check_interval_s,
    )
    app.state.importer = importer
    if settings.scheduled_import_enabled:
        await importer.start()
        logger.info("scheduled-import 已启动 (scan_backend=%s root=%s)", scan_backend, scan_local_root)

    # 问答评估:评测集存储 + 异步执行器(回答走线上同款检索链路,再 LLM 裁判打分)
    from app.services.eval.runner import EvalRunner
    from app.services.eval.scheduler import ScheduledEvaluator
    from app.services.eval.store import EvalStore

    app.state.eval_store = EvalStore(session_factory)
    app.state.eval_runner = EvalRunner(
        store=app.state.eval_store,
        repo=app.state.repo,
        vectors=app.state.vectors,
        embedder=app.state.embedder,
        max_concurrent=settings.eval_max_concurrent,
    )
    evaluator = ScheduledEvaluator(
        store=app.state.eval_store,
        runner=app.state.eval_runner,
        repo=app.state.repo,
        interval_min=settings.eval_interval_min,
        check_interval_s=settings.eval_check_interval_s,
    )
    app.state.evaluator = evaluator
    if settings.eval_schedule_enabled and settings.eval_interval_min > 0:
        await evaluator.start()
        logger.info("scheduled-eval 已启动 (每 %d 分钟一轮)", settings.eval_interval_min)

    # 自进化① 阶段 C:定时消费 eval 结果 → 自动产靶向 review(缺页/弱答/弱类;默认关)
    from app.services.eval.feedback_scheduler import ScheduledEvalFeedback

    eval_feedback = ScheduledEvalFeedback(
        repo=app.state.repo,
        store=app.state.eval_store,
        interval_min=settings.eval_feedback_interval_min,
        weak_score=settings.eval_feedback_weak_score,
        weak_folder_score=settings.eval_feedback_weak_folder_score,
        min_runs=settings.eval_feedback_min_runs,
        max_reviews=settings.eval_feedback_max_reviews,
        check_interval_s=settings.eval_feedback_check_interval_s,
    )
    app.state.eval_feedback = eval_feedback
    if settings.eval_feedback_enabled and settings.eval_feedback_interval_min > 0:
        await eval_feedback.start()
        logger.info(
            "scheduled-eval-feedback 已启动 (每 %d 分钟一轮)", settings.eval_feedback_interval_min
        )

    # 定时二次提炼(治理扫描;默认关,手动/API 触发为主)
    from app.services.refine.scheduler import ScheduledRefiner

    refiner = ScheduledRefiner(
        runner=app.state.refine_runner,
        repo=app.state.repo,
        interval_min=settings.refine_interval_min,
        check_interval_s=settings.refine_check_interval_s,
    )
    app.state.refiner = refiner
    if settings.refine_schedule_enabled and settings.refine_interval_min > 0:
        await refiner.start()
        logger.info("scheduled-refine 已启动 (每 %d 分钟一轮)", settings.refine_interval_min)

    # 自进化④ 阶段 B:定时 glossary 挖掘(从真实问答挖高频未覆盖业务词 → 建词条候选 review;默认关)
    from app.services.glossary.scheduler import ScheduledGlossaryMiner
    from app.services.ingest.prompt_registry import PromptRegistry
    from app.services.llm.client import complete as _llm_complete
    from app.services.llm.client import config_from_settings

    glossary_miner = ScheduledGlossaryMiner(
        repo=app.state.repo,
        llm_complete=_llm_complete,
        llm_config=config_from_settings(),
        prompts=PromptRegistry(app.state.repo),
        interval_min=settings.glossary_mining_interval_min,
        lookback_days=settings.glossary_mining_lookback_days,
        min_freq=settings.glossary_mining_min_freq,
        min_users=settings.glossary_mining_min_users,
        max_candidates=settings.glossary_mining_max_candidates,
        weak_score=settings.glossary_mining_weak_score,
        check_interval_s=settings.glossary_mining_check_interval_s,
    )
    app.state.glossary_miner = glossary_miner
    if settings.glossary_mining_enabled and settings.glossary_mining_interval_min > 0:
        await glossary_miner.start()
        logger.info("scheduled-glossary 已启动 (每 %d 分钟一轮)", settings.glossary_mining_interval_min)

    # 自进化③ 阶段 C:定时用户画像提炼(对各项目活跃用户周期性提炼画像;默认关)
    from app.services.profile.scheduler import ScheduledProfiler

    profiler = ScheduledProfiler(
        repo=app.state.repo,
        llm_complete=_llm_complete,
        llm_config=config_from_settings(),
        prompts=PromptRegistry(app.state.repo),
        interval_min=settings.profile_interval_min,
        lookback_days=settings.profile_lookback_days,
        min_turns=settings.profile_min_turns,
        min_support=settings.profile_min_support,
        max_terms=settings.profile_max_terms,
        check_interval_s=settings.profile_check_interval_s,
    )
    app.state.profiler = profiler
    if settings.profile_enabled and settings.profile_interval_min > 0:
        await profiler.start()
        logger.info("scheduled-profile 已启动 (每 %d 分钟一轮)", settings.profile_interval_min)

    # step 文件自动重载(零依赖轮询;生产默认关,开了就改 step 代码免重启即生效)
    app.state.step_watcher = None
    if settings.hot_reload_watch:
        from app.services.ingest.hot_reload import StepFileWatcher

        watcher = StepFileWatcher(interval_s=settings.hot_reload_watch_interval_s)
        await watcher.start()
        app.state.step_watcher = watcher

    yield
    # ── 关闭 ── 停定时任务 + 释放连接池
    if app.state.step_watcher is not None:
        await app.state.step_watcher.stop()
    await importer.stop()
    await evaluator.stop()
    await eval_feedback.stop()
    await refiner.stop()
    await glossary_miner.stop()
    await profiler.stop()
    await engine.dispose()
    logger.info("bye")


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title="BI-WIKI API",
        version="0.1.0",
        lifespan=lifespan,
    )

    # 可观测:OpenTelemetry(插桩 FastAPI + httpx)。必须在应用启动前调;otel 关则 no-op。
    setup_tracing(app)

    # 前后端分离 → 必须开 CORS,否则浏览器里的前端调不通后端。
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # 配额超限 → 403(M10-4)
    from fastapi import Request
    from fastapi.responses import JSONResponse

    from app.services.quota import QuotaError

    @app.exception_handler(QuotaError)
    async def _quota_handler(_request: Request, exc: QuotaError) -> JSONResponse:
        return JSONResponse(status_code=403, content={"detail": str(exc)})

    @app.get("/health")
    async def health() -> dict:
        return {"status": "ok", "app": settings.app_name}

    # 业务路由(M2 起):统一挂在 /api/v1 下
    from app.api.routes import (
        admin,
        agent,
        chat,
        evals,
        glossary,
        graph,
        jobs,
        lineage,
        me,
        pages,
        pipeline_config,
        profile,
        projects,
        refine,
        retrieve,
        reviews,
        search,
        sources,
        usage,
    )

    app.include_router(admin.router, prefix="/api/v1")
    app.include_router(me.router, prefix="/api/v1")
    app.include_router(usage.router, prefix="/api/v1")
    app.include_router(projects.router, prefix="/api/v1")
    app.include_router(pages.router, prefix="/api/v1")
    app.include_router(sources.router, prefix="/api/v1")
    app.include_router(jobs.router, prefix="/api/v1")
    app.include_router(reviews.router, prefix="/api/v1")
    app.include_router(search.router, prefix="/api/v1")
    app.include_router(graph.router, prefix="/api/v1")
    app.include_router(chat.router, prefix="/api/v1")
    app.include_router(evals.router, prefix="/api/v1")
    app.include_router(pipeline_config.router, prefix="/api/v1")
    app.include_router(refine.router, prefix="/api/v1")
    app.include_router(glossary.router, prefix="/api/v1")
    app.include_router(profile.router, prefix="/api/v1")
    app.include_router(agent.router, prefix="/api/v1")
    app.include_router(retrieve.router, prefix="/api/v1")
    app.include_router(lineage.router, prefix="/api/v1")

    return app


# uvicorn 入口:`uvicorn app.main:app`
app = create_app()
