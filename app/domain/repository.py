"""WikiRepository 抽象接口 —— 整个规模化设计的枢纽。

业务层(services)只依赖这个 Protocol,永不直接写 SQL 或读文件。
infra 层提供实现(M1:SqlWikiRepository 跑 SQLite;以后同一接口跑 Postgres)。
换底层存储 = 换实现,不动业务代码。

接口随里程碑增长:M1 先有 Page CRUD;keyword_search / graph_snapshot /
relevant_existing 等在对应里程碑(M6/M7)加入。
"""

from __future__ import annotations

from typing import Protocol
from uuid import UUID

from pydantic import BaseModel

from app.domain.models import (
    Conversation,
    Edge,
    Job,
    JobStatus,
    Message,
    Page,
    PageRevision,
    PipelineRecipe,
    Project,
    PromptTemplate,
    ReviewItem,
    ReviewStatus,
    Source,
    SourceConnection,
    UserProfile,
)


class ConflictError(Exception):
    """乐观锁冲突:期望版本与当前版本不符(他人已修改)。"""

    def __init__(self, current_version: int):
        super().__init__(f"version conflict: current={current_version}")
        self.current_version = current_version


class PageFilter(BaseModel):
    """list_pages 的过滤/分页条件。"""

    type: str | None = None
    q: str | None = None       # 关键词:按 title / slug 模糊匹配(后端搜索)
    limit: int = 100
    offset: int = 0
    include_deleted: bool = False


class DeletedCascade(BaseModel):
    """删除一页后,受影响的反向链接页(便于前端刷新 / 后续清理悬空链接)。"""

    page_id: UUID
    backlink_page_ids: list[UUID] = []


class ScoredPage(BaseModel):
    page: Page
    score: float


class WikiRepository(Protocol):
    # ── Project（M2 加入）──
    async def create_project(self, project: Project) -> Project:
        ...

    async def get_project(self, project_id: UUID) -> Project | None:
        ...

    async def set_auto_ingest(self, project_id: UUID, value: bool | None) -> Project | None:
        ...

    async def set_glossary_mining(self, project_id: UUID, value: bool | None) -> Project | None:
        ...

    async def set_scan_config(
        self, project_id: UUID, scan_prefix: str | None, scan_interval_min: int
    ) -> Project | None:
        ...

    async def set_meta(
        self,
        project_id: UUID,
        *,
        name: str | None = None,
        purpose_md: str | None = None,
        schema_md: str | None = None,
    ) -> Project | None:
        ...

    async def list_projects(self, owner_uid: str | None = None) -> list[Project]:
        ...

    # ── Page CRUD（M1 实现）──
    async def upsert_page(
        self,
        page: Page,
        *,
        expected_version: int | None = None,
        editor: str | None = None,
        reason: str = "edit",
    ) -> Page:
        """按 (project_id, slug) 落库。内容未变则不 bump version;已删除则复活。

        expected_version 非 None 时做乐观锁:与当前版本不符抛 ConflictError(M10-3)。
        内容变更会写一条 PageRevision(editor/reason 用于审计)。
        """
        ...

    async def list_revisions(self, project_id: UUID, page_id: UUID) -> list[PageRevision]:
        ...

    async def get_revision(
        self, project_id: UUID, page_id: UUID, version: int
    ) -> PageRevision | None:
        ...

    async def get_page(self, project_id: UUID, slug: str) -> Page | None:
        """取未删除的页;不存在或已软删除返回 None。"""
        ...

    async def get_page_by_id(self, project_id: UUID, page_id: UUID) -> Page | None:
        ...

    async def list_pages(self, project_id: UUID, f: PageFilter) -> list[Page]:
        ...

    async def keyword_search(
        self,
        project_id: UUID,
        query: str,
        limit: int,
        min_weight: float = 0.0,
        exact_query: str | None = None,
    ) -> list[ScoredPage]:
        """关键词检索(M6b 实现)。min_weight>0 时在 SQL 层按页 weight 过滤。

        exact_query:整段精准匹配锚(通常为用户原始 query),命中则远超碎片累加分。
        """
        ...

    # ── Edge（M7 加入,wikilink 图）──
    async def set_page_edges(
        self, project_id: UUID, from_id: UUID, to_slugs: list[str]
    ) -> None:
        """覆盖式设置某页的出边(先删旧再插新)。"""
        ...

    async def list_edges(self, project_id: UUID) -> list[Edge]:
        ...

    # ── Chat（M8 加入）──
    async def create_conversation(self, conversation: Conversation) -> Conversation:
        ...

    async def get_conversation(
        self, project_id: UUID, conversation_id: UUID
    ) -> Conversation | None:
        ...

    async def list_conversations(
        self, project_id: UUID, owner_uid: str | None = None
    ) -> list[Conversation]:
        ...

    async def rename_conversation(
        self, project_id: UUID, conversation_id: UUID, title: str
    ) -> Conversation | None:
        """改对话标题;不存在返回 None。"""
        ...

    async def delete_conversation(self, project_id: UUID, conversation_id: UUID) -> bool:
        """删对话及其消息;删除成功返回 True,不存在返回 False。"""
        ...

    async def add_message(self, message: Message) -> Message:
        ...

    async def list_messages(self, conversation_id: UUID) -> list[Message]:
        ...

    # ── 用户画像（自进化③）──
    async def get_user_profile(
        self, project_id: UUID, owner_uid: str
    ) -> UserProfile | None:
        ...

    async def upsert_user_profile(self, profile: UserProfile) -> UserProfile:
        """按 (project_id, owner_uid) upsert 画像。"""
        ...

    async def list_user_profiles(self, project_id: UUID) -> list[UserProfile]:
        ...

    async def delete_page(self, project_id: UUID, page_id: UUID) -> DeletedCascade:
        """软删除(置 deleted_at),返回受影响的反向链接。"""
        ...

    # ── Source（M4 加入）──
    async def create_source(self, source: Source) -> Source:
        ...

    async def get_source(self, project_id: UUID, source_id: UUID) -> Source | None:
        ...

    async def get_source_by_hash(self, project_id: UUID, content_hash: str) -> Source | None:
        """按内容哈希查重:同一文件已上传过则跳过重复存储。"""
        ...

    async def get_source_by_object_key(self, project_id: UUID, object_key: str) -> Source | None:
        """按对象 key 查重(定时扫描导入用)。"""
        ...

    async def get_source_by_scan_key(self, project_id: UUID, scan_key: str) -> Source | None:
        """按扫描源原始 key 查重(定时扫描导入用)。"""
        ...

    async def list_sources(
        self,
        project_id: UUID,
        limit: int = 100,
        offset: int = 0,
        filename: str | None = None,
    ) -> list[Source]:
        """列出来源。filename 非空时按文件名子串(不区分大小写)过滤。"""
        ...

    async def mark_source_ingested(self, project_id: UUID, source_id: UUID) -> None:
        """ingest 成功后标记来源已导入(写 ingested_at)。"""
        ...

    # ── 配额计量（M10-4，按 owner_uid）──
    async def count_projects(self, owner_uid: str) -> int:
        ...

    async def count_pages(self, owner_uid: str) -> int:
        ...

    async def sum_source_bytes(self, owner_uid: str) -> int:
        ...

    async def get_llm_chars(self, owner_uid: str) -> int:
        ...

    async def add_llm_chars(self, owner_uid: str, n: int) -> None:
        ...

    # ── Job（M5.5 加入）──
    async def create_job(self, job: Job) -> Job:
        ...

    async def get_job(self, job_id: UUID) -> Job | None:
        ...

    async def update_job(
        self,
        job_id: UUID,
        *,
        status: JobStatus | None = None,
        detail: str | None = None,
        result: dict | None = None,
        error: str | None = None,
    ) -> Job | None:
        ...

    async def list_jobs(self, project_id: UUID, limit: int = 100, offset: int = 0) -> list[Job]:
        ...

    # ── Review（M5.6 加入）──
    async def create_review(self, review: ReviewItem) -> ReviewItem:
        ...

    async def get_review(self, project_id: UUID, review_id: UUID) -> ReviewItem | None:
        ...

    async def list_reviews(
        self, project_id: UUID, status: ReviewStatus | None = None
    ) -> list[ReviewItem]:
        ...

    async def resolve_review(
        self, project_id: UUID, review_id: UUID, action: str
    ) -> ReviewItem | None:
        ...

    # ── prompt / recipe 注册表(项目 active → 全局 → 代码兜底);category 区分 prompt 域 ──
    async def get_active_prompt(
        self, project_id: UUID, key: str, category: str = "pipeline"
    ) -> PromptTemplate | None:
        ...

    async def upsert_prompt(
        self,
        project_id: UUID,
        key: str,
        body: str,
        notes: str = "",
        created_by: str | None = None,
        category: str = "pipeline",
    ) -> PromptTemplate:
        ...

    async def activate_prompt(
        self, project_id: UUID, key: str, version: int, category: str = "pipeline"
    ) -> PromptTemplate | None:
        ...

    async def get_recipe(self, project_id: UUID, name: str) -> PipelineRecipe | None:
        ...

    async def upsert_recipe(
        self, project_id: UUID, name: str, spec: dict, created_by: str | None = None
    ) -> PipelineRecipe:
        ...

    # ── 动态 pipeline:source_connection(db-introspect 取源连接)──
    async def create_connection(self, conn: SourceConnection) -> SourceConnection:
        ...

    async def list_connections(self, project_id: UUID) -> list[SourceConnection]:
        ...

    async def get_connection(self, project_id: UUID, conn_id: UUID) -> SourceConnection | None:
        ...

    async def delete_connection(self, project_id: UUID, conn_id: UUID) -> bool:
        ...

    # ── 后续里程碑加入(此处仅标注,接口届时扩展）──
    # async def keyword_search(self, project_id, q, limit) -> list[ScoredPage]:   # M6
    # async def graph_snapshot(self, project_id, focus, depth) -> GraphData:      # M7
    # async def relevant_existing(self, project_id, terms, embedding, k) -> ...:  # M5/M6
