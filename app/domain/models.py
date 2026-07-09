"""领域模型(纯 Pydantic,不依赖 DB)。

这些是业务层流转的对象。infra 层负责在它们与 ORM 行之间互转。
对应原项目里散落在 frontmatter 文件中的概念,这里收敛为强类型模型。
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Project(BaseModel):
    """一个知识库项目。schema_md / purpose_md 是喂给 ingest LLM 的上下文。"""

    id: UUID = Field(default_factory=uuid4)
    name: str
    schema_md: str = ""        # 原 schema.md:页面类型/路由规则
    purpose_md: str = ""       # 原 purpose.md:目标/关键问题
    owner_uid: str | None = None  # 拥有者(moa uid);多租户隔离用
    auto_ingest: bool | None = None  # 上传后是否自动 ingest;None=用全局默认
    glossary_mining: bool | None = None  # 是否参与定时 glossary 挖掘;None/True=参与,False=排除(全局 ENABLED 是总闸)
    scan_prefix: str | None = None   # 定时扫描的对象存储前缀(S3 路径)
    scan_interval_min: int = 0       # 扫描间隔(分钟);0=不扫
    created_at: datetime = Field(default_factory=utcnow)


class Page(BaseModel):
    """一个 wiki 页(实体/概念/来源/问题/…)。DB 模式下是一行,导出时是一个 .md。"""

    id: UUID = Field(default_factory=uuid4)
    project_id: UUID
    slug: str                              # 自然键:导出时即文件名(去 .md)
    type: str                              # entity|concept|source|query|...
    title: str
    body: str = ""                         # 正文(markdown)
    frontmatter: dict = Field(default_factory=dict)  # tags/related/sources/created 等其余字段
    weight: float = 1.0                    # 重要度(检索打分用)。weight_pin 优先,否则 frontmatter.weight,否则 1.0
    content_hash: str = ""                 # 内容指纹,用于增量同步与去重短路
    version: int = 1                       # 乐观锁(团队版用)
    created_at: datetime = Field(default_factory=utcnow)
    updated_at: datetime = Field(default_factory=utcnow)
    deleted_at: datetime | None = None     # 软删除

    def compute_hash(self) -> str:
        """对决定内容的字段做稳定哈希。frontmatter 用 sort_keys 保证顺序无关。"""
        payload = json.dumps(
            {
                "type": self.type,
                "title": self.title,
                "body": self.body,
                "frontmatter": self.frontmatter,
            },
            sort_keys=True,
            ensure_ascii=False,
        )
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class PageRevision(BaseModel):
    """页面的一个历史版本快照(每次内容变更记一条),支撑审计与回滚。"""

    id: UUID = Field(default_factory=uuid4)
    page_id: UUID
    version: int
    title: str
    body: str
    frontmatter: dict = Field(default_factory=dict)
    editor: str | None = None              # 修改者 uid(手动编辑时)
    reason: str = "edit"                   # edit | ingest | merge | restore
    created_at: datetime = Field(default_factory=utcnow)


class Edge(BaseModel):
    """wikilink 有向边:from_id 页正文里出现 [[to_slug]]。

    存 to_slug(而非 to_id)以容忍悬空链接——目标页可能尚未创建;
    解析后可回填 to_id。
    """

    project_id: UUID
    from_id: UUID
    to_slug: str
    to_id: UUID | None = None


class Source(BaseModel):
    """原始导入文档(PDF/DOCX/…)。正文经 ingest 生成 wiki 页。"""

    id: UUID = Field(default_factory=uuid4)
    project_id: UUID
    filename: str
    object_key: str                        # 在主对象存储里的 key(ingest 从这里读)
    hash: str                              # 内容 SHA256,跳过未变文件
    size_bytes: int = 0                    # 文件字节数(存储配额计量用)
    scan_key: str | None = None            # 来自定时扫描源的原始 key(去重用)
    created_at: datetime = Field(default_factory=utcnow)  # 上传时间,列表按它倒序
    ingested_at: datetime | None = None


class JobStatus(str, Enum):
    pending = "pending"
    running = "running"
    done = "done"
    error = "error"


class Job(BaseModel):
    """异步任务(M5.5:ingest)。状态/进度持久化到 DB,供前端轮询。"""

    id: UUID = Field(default_factory=uuid4)
    project_id: UUID
    type: str = "ingest"
    status: JobStatus = JobStatus.pending
    payload: dict = Field(default_factory=dict)   # 如 {"source_id": "..."}
    detail: str = ""                              # 人类可读的进度文本
    result: dict | None = None                    # 完成时的结果(IngestResult)
    error: str | None = None
    created_at: datetime = Field(default_factory=utcnow)
    updated_at: datetime = Field(default_factory=utcnow)


class Conversation(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    project_id: UUID
    owner_uid: str | None = None           # 创建者(moa uid);同项目下各用户各看各的
    title: str = "新对话"
    created_at: datetime = Field(default_factory=utcnow)
    updated_at: datetime = Field(default_factory=utcnow)


class Message(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    conversation_id: UUID
    role: str                                  # user | assistant
    content: str
    references: list[dict] = Field(default_factory=list)  # 回答引用的页 [{slug,title,type,score}]
    created_at: datetime = Field(default_factory=utcnow)


class UserProfile(BaseModel):
    """自进化③:用户/团队画像。后台从历史对话提炼「这个人是谁」,注入 system prompt(阶段 B)。

    键 = (project_id, owner_uid)。护栏见 docs/self-evolution-design.md §15:
      - 稳定信号才进 domains/terms;一次性/未确认的先落 tentative,不注入,复现才转正。
      - enabled=False 或 locked_fields 由用户控制,自动提炼让位于用户显式编辑(可见可纠偏)。
    """

    id: UUID = Field(default_factory=uuid4)
    project_id: UUID
    owner_uid: str                                     # (project_id, owner_uid) 唯一
    role: str = ""                                     # 角色/岗位/团队
    domains: list[str] = Field(default_factory=list)   # 常问领域/主题(稳定项)
    terms: list[dict] = Field(default_factory=list)    # 个人口径 [{term, meaning}]
    style: str = ""                                    # 偏好答案风格
    tentative: dict = Field(default_factory=dict)      # 未转正的候选信号(不注入,等复现)
    enabled: bool = True                               # 用户可关:False 则不注入(护栏)
    locked_fields: list[str] = Field(default_factory=list)  # 用户锁定的字段,自动提炼不覆盖
    version: int = 0                                   # 每次自动/手动更新 +1
    source_cursor: str = ""                            # 上次提炼消费到的最新消息时间(ISO;增量+幂等)
    updated_at: datetime = Field(default_factory=utcnow)
    updated_by: str = "profiler"                       # profiler | user(区分自动 vs 用户编辑)


class ReviewStatus(str, Enum):
    open = "open"
    resolved = "resolved"


class ReviewItem(BaseModel):
    """需要人工判断的事项(ingest 时由 LLM 产出):矛盾、重复、缺页、建议。"""

    id: UUID = Field(default_factory=uuid4)
    project_id: UUID
    type: str                                       # contradiction|duplicate|missing-page|suggestion
    title: str
    description: str = ""
    options: list[str] = Field(default_factory=list)        # 预设动作,如 ["Create Page", "Skip"]
    search_queries: list[str] = Field(default_factory=list)  # 缺页/建议附带的可深挖搜索词
    pages: list[str] = Field(default_factory=list)           # 关联页 slug
    source_id: UUID | None = None                            # 来自哪个 source 的 ingest
    status: ReviewStatus = ReviewStatus.open
    resolved_action: str | None = None
    created_at: datetime = Field(default_factory=utcnow)
    updated_at: datetime = Field(default_factory=utcnow)


class PromptTemplate(BaseModel):
    """可配置 prompt(全部域共用此表)。project_id=None 表示全局默认。

    解析优先级:项目 active 版本 → 全局默认 → 代码内置常量(由 PromptRegistry 兜底)。
    每个 (project_id, category, key) 仅一条 active。
    """

    id: UUID = Field(default_factory=uuid4)
    project_id: UUID | None = None                 # None = 全局默认
    category: str = "pipeline"                      # pipeline|chat|search|eval —— prompt 归属域
    key: str                                       # 域内短名:analysis|generation|system|rewrite|judge…
    version: int = 1
    body: str = ""                                 # 模板正文,支持 {var} 占位
    active: bool = True
    notes: str = ""
    created_by: str | None = None
    created_at: datetime = Field(default_factory=utcnow)


class PipelineRecipe(BaseModel):
    """可配置 ingest 流程(动态 pipeline)。project_id=None 表示全局默认。

    spec = {"steps": [{"use": "<step>", ...cfg}, ...]}。解析优先级同 PromptTemplate。
    """

    id: UUID = Field(default_factory=uuid4)
    project_id: UUID | None = None                 # None = 全局默认
    name: str                                      # document|table-json|db-introspect|...
    version: int = 1
    spec: dict = Field(default_factory=dict)       # 有序 steps + 每步 cfg
    active: bool = True
    created_by: str | None = None
    created_at: datetime = Field(default_factory=utcnow)


class SourceConnection(BaseModel):
    """取源连接(db-introspect 等 provider)。不存明文密钥,只存 secret_ref 指向 env/secret-manager。"""

    id: UUID = Field(default_factory=uuid4)
    project_id: UUID
    provider: str = "db-introspect"
    config: dict = Field(default_factory=dict)     # engine/host/port/db/user/scope/dsn 等(无密码)
    secret_ref: str | None = None                  # 指向 env 的键名,非明文密钥
    scan_interval_min: int = 0                     # 定时 introspect 间隔(0=不定时)
    created_at: datetime = Field(default_factory=utcnow)
