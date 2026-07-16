"""pytest 异步夹具。

测试始终使用独立 PostgreSQL 测试库。优先读取 TEST_DATABASE_URL；未配置时为兼容
现有本地环境，才从 DATABASE_URL 派生 `<database>_test`。任何 drop/create 前都会执行
防误连校验。pyproject 里 asyncio_mode=auto，async 测试无需逐个加装饰器。
"""

from __future__ import annotations

from datetime import datetime, timezone
from uuid import UUID, uuid4

import pytest_asyncio
from sqlalchemy.engine import make_url

from app.config import get_settings
from app.infra.db.base import make_engine, make_session_factory
from app.infra.db.orm import Base, ProjectORM
from app.infra.repo_sql import SqlWikiRepository


def _test_database_url() -> str:
    """返回经过防误连校验的 PostgreSQL 测试库 URL。"""
    settings = get_settings()
    runtime_url = make_url(settings.database_url)
    if settings.test_database_url:
        test_url = make_url(settings.test_database_url)
    else:
        test_url = runtime_url.set(database=f"{runtime_url.database}_test")

    if not test_url.drivername.startswith("postgresql"):
        raise RuntimeError("测试必须使用 PostgreSQL；TEST_DATABASE_URL 不能指向其他数据库")
    if not test_url.database or not test_url.database.lower().endswith("_test"):
        raise RuntimeError("拒绝运行破坏性测试：PostgreSQL 测试库名必须以 _test 结尾")
    if test_url == runtime_url:
        raise RuntimeError("拒绝运行破坏性测试：TEST_DATABASE_URL 不能等于 DATABASE_URL")
    return test_url.render_as_string(hide_password=False)


@pytest_asyncio.fixture
async def engine():
    eng = make_engine(_test_database_url())
    # 每个测试前 drop+create 保证表干净隔离;结束后清掉。
    async with eng.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    yield eng
    async with eng.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await eng.dispose()


@pytest_asyncio.fixture
async def session_factory(engine):
    return make_session_factory(engine)


@pytest_asyncio.fixture
async def repo(session_factory) -> SqlWikiRepository:
    return SqlWikiRepository(session_factory)


@pytest_asyncio.fixture
async def store(tmp_path):
    from app.infra.storage.local import LocalObjectStore

    return LocalObjectStore(str(tmp_path / "storage"))


class FakeEmbedder:
    """确定性假 embedder:词哈希成 16 维袋向量。同进程内一致,够测 RRF/向量路。"""

    dim = 16

    async def embed(self, texts: list[str]) -> list[list[float]]:
        out = []
        for t in texts:
            v = [0.0] * self.dim
            for w in t.lower().replace("\n", " ").split():
                v[hash(w) % self.dim] += 1.0
            out.append(v)
        return out


@pytest_asyncio.fixture
async def embedder():
    return FakeEmbedder()


@pytest_asyncio.fixture
async def vectors():
    from app.infra.vectors.memory import MemoryVectorStore

    return MemoryVectorStore()


@pytest_asyncio.fixture
async def project_id(session_factory) -> UUID:
    """种一条项目记录,返回其 id(Page 有外键指向 projects)。"""
    pid = uuid4()
    async with session_factory() as s:
        async with s.begin():
            s.add(
                ProjectORM(
                    id=str(pid),
                    name="test-project",
                    schema_md="",
                    purpose_md="",
                    created_at=datetime.now(timezone.utc),
                )
            )
    return pid


@pytest_asyncio.fixture
async def app(session_factory, store, embedder, vectors):
    """测试用 ASGI app:repo + store + embedder + vectors 注入测试资源,不走 lifespan。

    需要 LLM 的测试可在用例里设 app.state.llm_complete = <fake> 来注入。
    """
    from app.main import create_app
    from app.services.ingest.runner import IngestJobRunner
    from app.services.llm.client import complete as default_complete

    application = create_app()
    application.state.repo = SqlWikiRepository(session_factory)
    application.state.store = store
    application.state.embedder = embedder
    application.state.vectors = vectors
    application.state.llm_complete = None  # 默认不接 LLM;ingest 测试自行注入 fake
    application.state.llm_stream = None    # chat 测试自行注入 fake 流式
    # 默认 dev 认证(固定用户 dev);多租户测试可替换成别的 uid
    from app.services.auth.dev import DevAuthProvider

    application.state.auth_provider = DevAuthProvider("dev", "测试用户")
    # runner 用 provider 动态取 llm_complete,使测试里后设的 fake 也能生效
    application.state.job_runner = IngestJobRunner(
        repo=application.state.repo,
        store=application.state.store,
        llm_complete_provider=lambda: application.state.llm_complete or default_complete,
        embedder=embedder,
        vectors=vectors,
    )
    # 评估:存储 + 执行器(同样用 provider 动态取 fake llm)
    from app.services.eval.runner import EvalRunner
    from app.services.eval.store import EvalStore

    application.state.eval_store = EvalStore(session_factory)
    application.state.eval_runner = EvalRunner(
        store=application.state.eval_store,
        repo=application.state.repo,
        vectors=vectors,
        embedder=embedder,
        llm_complete_provider=lambda: application.state.llm_complete or default_complete,
    )
    # 二次提炼执行器:同样动态取 fake llm,使 eval→refine 闭环测试可注入
    from app.services.refine.runner import RefineJobRunner

    application.state.refine_runner = RefineJobRunner(
        repo=application.state.repo,
        vectors=vectors,
        embedder=embedder,
        llm_complete_provider=lambda: application.state.llm_complete or default_complete,
    )
    return application


@pytest_asyncio.fixture
async def client(app):
    """HTTP 测试客户端,驱动上面的测试 app。"""
    from httpx import ASGITransport, AsyncClient

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        yield c
