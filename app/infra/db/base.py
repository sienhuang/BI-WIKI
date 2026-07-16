"""SQLAlchemy async 引擎与会话工厂。

- make_engine / make_session_factory:可传入 url(测试用临时库),默认读配置。
- init_db:建表。M1 直接 create_all 快速推进;迁移工具 Alembic 留待后续里程碑。
- ensure_sqlite_dir:SQLite 文件库需要父目录存在,这里自动创建。
"""

from __future__ import annotations

import os

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.config import get_settings
from app.infra.db.orm import Base


def _ensure_sqlite_dir(url: str) -> None:
    """若是 SQLite 文件库,确保其父目录存在(内存库 :memory: 跳过)。"""
    if not url.startswith("sqlite"):
        return
    # 形如 sqlite+aiosqlite:///./data/biwiki.db → 取出 ./data/biwiki.db
    path = url.split(":///", 1)[-1] if ":///" in url else ""
    if not path or path == ":memory:":
        return
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)


def make_engine(url: str | None = None) -> AsyncEngine:
    target = url or get_settings().database_url
    _ensure_sqlite_dir(target)
    return create_async_engine(target, echo=False, future=True)


def make_session_factory(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    # expire_on_commit=False:commit 后仍能读对象属性,避免再发查询。
    return async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


async def init_db(engine: AsyncEngine) -> None:
    """建表 + 轻量 schema 补丁。生产环境应改用 Alembic 迁移。"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        # create_all 不会给「已存在的表」加新列。这里幂等补 M10 的 owner_uid。
        # (Postgres 支持 ADD COLUMN IF NOT EXISTS;SQLite 不支持,但本项目用 PG。)
        if str(engine.url).startswith("postgresql"):
            await conn.exec_driver_sql(
                "ALTER TABLE projects ADD COLUMN IF NOT EXISTS owner_uid VARCHAR(64)"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE sources ADD COLUMN IF NOT EXISTS size_bytes INTEGER DEFAULT 0"
            )
            # 已存在的来源行回填上传时间(now() 兜底),保证按 created_at 倒序时不为 NULL
            await conn.exec_driver_sql(
                "ALTER TABLE sources ADD COLUMN IF NOT EXISTS created_at TIMESTAMPTZ DEFAULT now()"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE projects ADD COLUMN IF NOT EXISTS auto_ingest BOOLEAN"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE projects ADD COLUMN IF NOT EXISTS glossary_mining BOOLEAN"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE conversations ADD COLUMN IF NOT EXISTS owner_uid VARCHAR(64)"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE projects ADD COLUMN IF NOT EXISTS scan_prefix VARCHAR"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE projects ADD COLUMN IF NOT EXISTS scan_interval_min INTEGER DEFAULT 0"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE sources ADD COLUMN IF NOT EXISTS scan_key VARCHAR"
            )
            # 页面重要度(检索打分用);旧行默认 1.0
            await conn.exec_driver_sql(
                "ALTER TABLE pages ADD COLUMN IF NOT EXISTS weight DOUBLE PRECISION DEFAULT 1.0"
            )
            # 评估:文件夹归属 + 运行的按文件夹得分明细
            await conn.exec_driver_sql(
                "ALTER TABLE eval_items ADD COLUMN IF NOT EXISTS folder_id VARCHAR(36)"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_runs ADD COLUMN IF NOT EXISTS folder_id VARCHAR(36)"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_runs ADD COLUMN IF NOT EXISTS folder_scores JSON DEFAULT '{}'"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_results ADD COLUMN IF NOT EXISTS folder VARCHAR DEFAULT '默认'"
            )
            # 召回成功率(A 方案:金标页 hit@k)
            await conn.exec_driver_sql(
                "ALTER TABLE eval_items ADD COLUMN IF NOT EXISTS expected_slugs JSON"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_items ADD COLUMN IF NOT EXISTS recall_goal TEXT"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_results ADD COLUMN IF NOT EXISTS recall_hit BOOLEAN"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_runs ADD COLUMN IF NOT EXISTS recall_rate DOUBLE PRECISION"
            )
            # 评估目标：普通问答或 BI Agent 固定链路；Agent 详情随结果持久化
            await conn.exec_driver_sql(
                "ALTER TABLE eval_items ADD COLUMN IF NOT EXISTS "
                "target VARCHAR(32) NOT NULL DEFAULT 'chat'"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_items ADD COLUMN IF NOT EXISTS "
                "agent_execute BOOLEAN NOT NULL DEFAULT FALSE"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_results ADD COLUMN IF NOT EXISTS "
                "target VARCHAR(32) NOT NULL DEFAULT 'chat'"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_results ADD COLUMN IF NOT EXISTS details JSON DEFAULT '{}'"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_items ADD COLUMN IF NOT EXISTS criteria JSON DEFAULT '{}'"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_results ADD COLUMN IF NOT EXISTS metrics JSON DEFAULT '{}'"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE eval_runs ADD COLUMN IF NOT EXISTS capability_scores JSON DEFAULT '{}'"
            )
            # 全部 prompt 共用 prompt_templates;加 category 区分域,回填存量行 = 'pipeline'
            await conn.exec_driver_sql(
                "ALTER TABLE prompt_templates ADD COLUMN IF NOT EXISTS "
                "category VARCHAR(32) NOT NULL DEFAULT 'pipeline'"
            )
            # 唯一约束 (project_id,key,version) → (project_id,category,key,version);幂等切换
            await conn.exec_driver_sql(
                "ALTER TABLE prompt_templates DROP CONSTRAINT IF EXISTS uq_prompt_pkv"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE prompt_templates DROP CONSTRAINT IF EXISTS uq_prompt_ckv"
            )
            await conn.exec_driver_sql(
                "ALTER TABLE prompt_templates ADD CONSTRAINT uq_prompt_ckv "
                "UNIQUE (project_id, category, key, version)"
            )
