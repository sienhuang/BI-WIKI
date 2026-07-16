"""SQLAlchemy ORM 映射(declarative)。

设计说明:
  - 主键 UUID 统一存为 String(36),便于 SQLite/Postgres 通用(Postgres 可后续换原生 UUID 列)。
  - frontmatter 用 JSON 列(SQLite 与 Postgres 都支持)。
  - 表结构对齐 plans/scaling 的 Phase 2 模型,M1 先用 SQLite 跑同一套映射。
  - ORM 模型仅用于持久化;业务层流转的是 domain.models 里的 Pydantic 模型,
    二者在 repo 层互转(避免领域层被 ORM 绑架)。
"""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy import JSON
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class ProjectORM(Base):
    __tablename__ = "projects"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    schema_md: Mapped[str] = mapped_column(Text, default="")     # 原 schema.md
    purpose_md: Mapped[str] = mapped_column(Text, default="")    # 原 purpose.md
    owner_uid: Mapped[str | None] = mapped_column(String(64), nullable=True, index=True)
    auto_ingest: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    glossary_mining: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    scan_prefix: Mapped[str | None] = mapped_column(String, nullable=True)
    scan_interval_min: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class PageORM(Base):
    __tablename__ = "pages"
    __table_args__ = (UniqueConstraint("project_id", "slug", name="uq_pages_project_slug"),)

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("projects.id", ondelete="CASCADE"), nullable=False, index=True
    )
    slug: Mapped[str] = mapped_column(String, nullable=False)
    type: Mapped[str] = mapped_column(String, nullable=False, index=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    body: Mapped[str] = mapped_column(Text, default="")
    frontmatter: Mapped[dict] = mapped_column(JSON, default=dict)
    weight: Mapped[float] = mapped_column(Float, default=1.0, nullable=False, index=True)
    content_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class PageRevisionORM(Base):
    __tablename__ = "page_revisions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    page_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    version: Mapped[int] = mapped_column(Integer, nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    body: Mapped[str] = mapped_column(Text, default="")
    frontmatter: Mapped[dict] = mapped_column(JSON, default=dict)
    editor: Mapped[str | None] = mapped_column(String(64), nullable=True)
    reason: Mapped[str] = mapped_column(String, default="edit")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class EdgeORM(Base):
    __tablename__ = "edges"

    # 复合主键:同一来源页对同一目标 slug 只有一条边
    project_id: Mapped[str] = mapped_column(String(36), primary_key=True)
    from_id: Mapped[str] = mapped_column(String(36), primary_key=True, index=True)
    to_slug: Mapped[str] = mapped_column(String, primary_key=True)
    to_id: Mapped[str | None] = mapped_column(String(36), nullable=True, index=True)


class SourceORM(Base):
    __tablename__ = "sources"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("projects.id", ondelete="CASCADE"), nullable=False, index=True
    )
    filename: Mapped[str] = mapped_column(String, nullable=False)
    object_key: Mapped[str] = mapped_column(String, nullable=False)
    hash: Mapped[str] = mapped_column(String(64), nullable=False)
    size_bytes: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    scan_key: Mapped[str | None] = mapped_column(String, nullable=True, index=True)
    created_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    ingested_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class UsageCounterORM(Base):
    """按用户累计的用量(无法从现有数据派生的部分,如 LLM 字符数)。"""

    __tablename__ = "usage_counters"

    owner_uid: Mapped[str] = mapped_column(String(64), primary_key=True)
    llm_chars: Mapped[int] = mapped_column(BigInteger, default=0, nullable=False)


class JobORM(Base):
    __tablename__ = "jobs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    type: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[str] = mapped_column(String, nullable=False, index=True)
    payload: Mapped[dict] = mapped_column(JSON, default=dict)
    detail: Mapped[str] = mapped_column(Text, default="")
    result: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    error: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class ConversationORM(Base):
    __tablename__ = "conversations"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    owner_uid: Mapped[str | None] = mapped_column(String(64), nullable=True, index=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class MessageORM(Base):
    __tablename__ = "messages"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    conversation_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    role: Mapped[str] = mapped_column(String, nullable=False)
    content: Mapped[str] = mapped_column(Text, default="")
    references: Mapped[list] = mapped_column(JSON, default=list)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class UserProfileORM(Base):
    """自进化③:用户画像。(project_id, owner_uid) 唯一。新表,create_all 自动建。"""

    __tablename__ = "user_profiles"
    __table_args__ = (
        UniqueConstraint("project_id", "owner_uid", name="uq_user_profiles_project_owner"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    owner_uid: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    role: Mapped[str] = mapped_column(Text, default="")
    domains: Mapped[list] = mapped_column(JSON, default=list)
    terms: Mapped[list] = mapped_column(JSON, default=list)
    style: Mapped[str] = mapped_column(Text, default="")
    tentative: Mapped[dict] = mapped_column(JSON, default=dict)
    enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    locked_fields: Mapped[list] = mapped_column(JSON, default=list)
    version: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    source_cursor: Mapped[str] = mapped_column(String, default="")
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_by: Mapped[str] = mapped_column(String(32), default="profiler")


class EvalFolderORM(Base):
    """评测集的文件夹(一个评测套件)。题目归属某个文件夹,按文件夹组织与运行。"""

    __tablename__ = "eval_folders"
    __table_args__ = (UniqueConstraint("project_id", "name", name="uq_eval_folders_project_name"),)

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class EvalItemORM(Base):
    """评测集里的一道题:问题 + 可选参考答案。是稳定的回归基准。"""

    __tablename__ = "eval_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    folder_id: Mapped[str | None] = mapped_column(String(36), nullable=True, index=True)
    question: Mapped[str] = mapped_column(Text, nullable=False)
    target: Mapped[str] = mapped_column(String(32), default="chat", nullable=False)
    agent_execute: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    reference_answer: Mapped[str | None] = mapped_column(Text, nullable=True)
    tags: Mapped[list] = mapped_column(JSON, default=list)
    expected_slugs: Mapped[list] = mapped_column(JSON, default=list)  # 金标页模式(glob);hit@k
    recall_goal: Mapped[str | None] = mapped_column(Text, nullable=True)  # 召回要求(自然语言),LLM 判定
    criteria: Mapped[dict] = mapped_column(JSON, default=dict)
    enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class EvalRunORM(Base):
    """一次评测运行(跑全套题 → 打分 → 聚合)。多次运行可比,看修改变好/变坏。"""

    __tablename__ = "eval_runs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    folder_id: Mapped[str | None] = mapped_column(String(36), nullable=True)  # 本轮针对的文件夹;空=全部
    status: Mapped[str] = mapped_column(String, nullable=False, index=True)  # pending|running|done|error
    trigger: Mapped[str] = mapped_column(String, default="manual")           # manual|scheduled
    model: Mapped[str | None] = mapped_column(String, nullable=True)         # 当时的 llm_model 快照
    note: Mapped[str] = mapped_column(Text, default="")                      # 备注(如「改了血缘后」)
    item_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    avg_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    recall_rate: Mapped[float | None] = mapped_column(Float, nullable=True)  # 召回成功率(有金标的题里 hit@k 占比)
    # 各文件夹得分明细:{folder_name: {"avg": float, "count": int, "recall": float, "recall_count": int}}
    folder_scores: Mapped[dict] = mapped_column(JSON, default=dict)
    capability_scores: Mapped[dict] = mapped_column(JSON, default=dict)
    error: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class EvalResultORM(Base):
    """某次运行里某道题的结果:回答 + 分数 + 裁判理由。"""

    __tablename__ = "eval_results"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    run_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    item_id: Mapped[str | None] = mapped_column(String(36), nullable=True)
    question: Mapped[str] = mapped_column(Text, nullable=False)
    target: Mapped[str] = mapped_column(String(32), default="chat", nullable=False)
    folder: Mapped[str] = mapped_column(String, default="默认", nullable=False)  # 文件夹名快照
    reference_answer: Mapped[str | None] = mapped_column(Text, nullable=True)
    answer: Mapped[str] = mapped_column(Text, default="")
    score: Mapped[float | None] = mapped_column(Float, nullable=True)   # 0-100,None=回答/裁判失败
    recall_hit: Mapped[bool | None] = mapped_column(Boolean, nullable=True)  # 召回是否命中金标;None=该题无金标
    reason: Mapped[str] = mapped_column(Text, default="")
    refs: Mapped[list] = mapped_column(JSON, default=list)       # 命中的引用页
    details: Mapped[dict] = mapped_column(JSON, default=dict)    # agent_chain 结构化轨迹
    metrics: Mapped[dict] = mapped_column(JSON, default=dict)    # target-specific 能力检查
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class ReviewItemORM(Base):
    __tablename__ = "review_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    type: Mapped[str] = mapped_column(String, nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str] = mapped_column(Text, default="")
    options: Mapped[list] = mapped_column(JSON, default=list)
    search_queries: Mapped[list] = mapped_column(JSON, default=list)
    pages: Mapped[list] = mapped_column(JSON, default=list)
    source_id: Mapped[str | None] = mapped_column(String(36), nullable=True)
    status: Mapped[str] = mapped_column(String, nullable=False, index=True)
    resolved_action: Mapped[str | None] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class PromptTemplateORM(Base):
    """可配置 prompt 注册表(全部 prompt 共用此表)。project_id 为 NULL 即全局默认。

    category 区分 prompt 归属域:'pipeline'(ingest)/'chat'/'search'/'eval'。
    唯一性按 (project_id, category, key, version);同一 key 可在不同 category 下复用短名。
    """

    __tablename__ = "prompt_templates"
    __table_args__ = (
        UniqueConstraint("project_id", "category", "key", "version", name="uq_prompt_ckv"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str | None] = mapped_column(String(36), nullable=True, index=True)
    category: Mapped[str] = mapped_column(String(32), nullable=False, default="pipeline", index=True)
    key: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    body: Mapped[str] = mapped_column(Text, default="")
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, index=True)
    notes: Mapped[str] = mapped_column(Text, default="")
    created_by: Mapped[str | None] = mapped_column(String(64), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class PipelineRecipeORM(Base):
    """可配置 ingest 流程注册表(动态 pipeline)。project_id 为 NULL 即全局默认。"""

    __tablename__ = "pipeline_recipes"
    __table_args__ = (UniqueConstraint("project_id", "name", "version", name="uq_recipe_pnv"),)

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str | None] = mapped_column(String(36), nullable=True, index=True)
    name: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    spec: Mapped[dict] = mapped_column(JSON, default=dict)
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, index=True)
    created_by: Mapped[str | None] = mapped_column(String(64), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class SourceConnectionORM(Base):
    """取源连接(db-introspect 等)。config 存 JSON,不存明文密钥(secret_ref 指向 env)。"""

    __tablename__ = "source_connections"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    project_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    provider: Mapped[str] = mapped_column(String(64), nullable=False, default="db-introspect")
    config: Mapped[dict] = mapped_column(JSON, default=dict)
    secret_ref: Mapped[str | None] = mapped_column(String(128), nullable=True)
    scan_interval_min: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
