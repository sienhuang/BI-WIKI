"""SqlWikiRepository —— WikiRepository 的 SQL 实现(M1 跑 SQLite,同代码可跑 Postgres)。

职责:
  - 在 domain.models（Pydantic）与 ORM 行之间互转,使领域层不被 ORM 绑架。
  - 实现 Page 的 upsert/get/list/delete 语义。
"""

from __future__ import annotations

from uuid import UUID, uuid4

from sqlalchemy import delete, func, or_, select
from sqlalchemy.dialects.postgresql import insert as _pg_insert
from sqlalchemy.dialects.sqlite import insert as _sqlite_insert
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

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
    utcnow,
)
from app.domain.repository import ConflictError, DeletedCascade, PageFilter, ScoredPage
from app.services.search.tokenize import tokenize
from app.infra.db.orm import (
    ConversationORM,
    EdgeORM,
    JobORM,
    MessageORM,
    PageORM,
    PageRevisionORM,
    PipelineRecipeORM,
    ProjectORM,
    PromptTemplateORM,
    ReviewItemORM,
    SourceConnectionORM,
    SourceORM,
    UsageCounterORM,
    UserProfileORM,
)


def _owned_projects_subq(owner_uid: str):
    return select(ProjectORM.id).where(ProjectORM.owner_uid == owner_uid).scalar_subquery()


def _prompt_to_domain(row: PromptTemplateORM) -> PromptTemplate:
    return PromptTemplate(
        id=UUID(row.id),
        project_id=UUID(row.project_id) if row.project_id else None,
        category=row.category,
        key=row.key,
        version=row.version,
        body=row.body or "",
        active=row.active,
        notes=row.notes or "",
        created_by=row.created_by,
        created_at=row.created_at,
    )


def _recipe_to_domain(row: PipelineRecipeORM) -> PipelineRecipe:
    return PipelineRecipe(
        id=UUID(row.id),
        project_id=UUID(row.project_id) if row.project_id else None,
        name=row.name,
        version=row.version,
        spec=row.spec or {},
        active=row.active,
        created_by=row.created_by,
        created_at=row.created_at,
    )


def _connection_to_domain(row: SourceConnectionORM) -> SourceConnection:
    return SourceConnection(
        id=UUID(row.id),
        project_id=UUID(row.project_id),
        provider=row.provider,
        config=row.config or {},
        secret_ref=row.secret_ref,
        scan_interval_min=row.scan_interval_min,
        created_at=row.created_at,
    )


def _revision_to_domain(row: PageRevisionORM) -> PageRevision:
    return PageRevision(
        id=UUID(row.id),
        page_id=UUID(row.page_id),
        version=row.version,
        title=row.title,
        body=row.body,
        frontmatter=row.frontmatter or {},
        editor=row.editor,
        reason=row.reason,
        created_at=row.created_at,
    )


def _review_to_domain(row: ReviewItemORM) -> ReviewItem:
    return ReviewItem(
        id=UUID(row.id),
        project_id=UUID(row.project_id),
        type=row.type,
        title=row.title,
        description=row.description or "",
        options=row.options or [],
        search_queries=row.search_queries or [],
        pages=row.pages or [],
        source_id=UUID(row.source_id) if row.source_id else None,
        status=ReviewStatus(row.status),
        resolved_action=row.resolved_action,
        created_at=row.created_at,
        updated_at=row.updated_at,
    )


def _source_to_domain(row: SourceORM) -> Source:
    return Source(
        id=UUID(row.id),
        project_id=UUID(row.project_id),
        filename=row.filename,
        object_key=row.object_key,
        hash=row.hash,
        size_bytes=row.size_bytes or 0,
        scan_key=row.scan_key,
        created_at=row.created_at or utcnow(),
        ingested_at=row.ingested_at,
    )


def _job_to_domain(row: JobORM) -> Job:
    return Job(
        id=UUID(row.id),
        project_id=UUID(row.project_id),
        type=row.type,
        status=JobStatus(row.status),
        payload=row.payload or {},
        detail=row.detail or "",
        result=row.result,
        error=row.error,
        created_at=row.created_at,
        updated_at=row.updated_at,
    )


def _project_to_domain(row: ProjectORM) -> Project:
    return Project(
        id=UUID(row.id),
        name=row.name,
        schema_md=row.schema_md,
        purpose_md=row.purpose_md,
        owner_uid=row.owner_uid,
        auto_ingest=row.auto_ingest,
        glossary_mining=row.glossary_mining,
        scan_prefix=row.scan_prefix,
        scan_interval_min=row.scan_interval_min or 0,
        created_at=row.created_at,
    )


def _effective_weight(frontmatter: dict | None) -> float:
    """据 frontmatter 算有效重要度:weight_pin(手动置顶)优先 > weight(自动派生)> 1.0。"""
    fm = frontmatter or {}
    for key in ("weight_pin", "weight"):
        v = fm.get(key)
        if v is not None:
            try:
                return float(v)
            except (TypeError, ValueError):
                pass
    return 1.0


def _to_domain(row: PageORM) -> Page:
    return Page(
        id=UUID(row.id),
        project_id=UUID(row.project_id),
        slug=row.slug,
        type=row.type,
        title=row.title,
        body=row.body,
        frontmatter=row.frontmatter or {},
        weight=row.weight if row.weight is not None else 1.0,
        content_hash=row.content_hash,
        version=row.version,
        created_at=row.created_at,
        updated_at=row.updated_at,
        deleted_at=row.deleted_at,
    )


def _edge_insert(bind):
    """据方言选支持 ON CONFLICT 的 insert 构造器(Postgres / SQLite 都支持)。"""
    name = getattr(getattr(bind, "dialect", None), "name", "")
    return _sqlite_insert(EdgeORM) if name == "sqlite" else _pg_insert(EdgeORM)


class SqlWikiRepository:
    def __init__(self, session_factory: async_sessionmaker[AsyncSession]):
        self._sf = session_factory

    # ── Project ──
    async def create_project(self, project: Project) -> Project:
        async with self._sf() as s:
            async with s.begin():
                row = ProjectORM(
                    id=str(project.id),
                    name=project.name,
                    schema_md=project.schema_md,
                    purpose_md=project.purpose_md,
                    owner_uid=project.owner_uid,
                    auto_ingest=project.auto_ingest,
                    glossary_mining=project.glossary_mining,
                    scan_prefix=project.scan_prefix,
                    scan_interval_min=project.scan_interval_min,
                    created_at=project.created_at,
                )
                s.add(row)
            return _project_to_domain(row)

    async def get_project(self, project_id: UUID) -> Project | None:
        async with self._sf() as s:
            row = await s.get(ProjectORM, str(project_id))
            return _project_to_domain(row) if row else None

    async def set_auto_ingest(self, project_id: UUID, value: bool | None) -> Project | None:
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(ProjectORM, str(project_id))
                if row is None:
                    return None
                row.auto_ingest = value
            return _project_to_domain(row)

    async def set_glossary_mining(self, project_id: UUID, value: bool | None) -> Project | None:
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(ProjectORM, str(project_id))
                if row is None:
                    return None
                row.glossary_mining = value
            return _project_to_domain(row)

    async def set_scan_config(
        self, project_id: UUID, scan_prefix: str | None, scan_interval_min: int
    ) -> Project | None:
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(ProjectORM, str(project_id))
                if row is None:
                    return None
                # 归一化:剥掉 ./ 和开头 /,避免与对象 key 匹配不上
                pref = (scan_prefix or "").strip()
                while pref.startswith("./"):
                    pref = pref[2:]
                pref = pref.lstrip("/")
                row.scan_prefix = pref or None
                row.scan_interval_min = max(0, scan_interval_min)
            return _project_to_domain(row)

    async def set_meta(
        self,
        project_id: UUID,
        *,
        name: str | None = None,
        purpose_md: str | None = None,
        schema_md: str | None = None,
    ) -> Project | None:
        """改项目元信息(只更新显式传入的字段:名字 / 目标描述 / schema)。"""
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(ProjectORM, str(project_id))
                if row is None:
                    return None
                if name is not None:
                    row.name = name
                if purpose_md is not None:
                    row.purpose_md = purpose_md
                if schema_md is not None:
                    row.schema_md = schema_md
            return _project_to_domain(row)

    async def list_projects(self, owner_uid: str | None = None) -> list[Project]:
        async with self._sf() as s:
            stmt = select(ProjectORM)
            if owner_uid is not None:
                # 拥有者匹配,或历史无主项目(owner_uid 为空)
                stmt = stmt.where(
                    or_(ProjectORM.owner_uid == owner_uid, ProjectORM.owner_uid.is_(None))
                )
            stmt = stmt.order_by(ProjectORM.created_at.desc())
            rows = (await s.execute(stmt)).scalars().all()
            return [_project_to_domain(r) for r in rows]

    # ── Page ──
    async def upsert_page(
        self,
        page: Page,
        *,
        expected_version: int | None = None,
        editor: str | None = None,
        reason: str = "edit",
    ) -> Page:
        # 内容指纹:调用方没给就现算
        content_hash = page.content_hash or page.compute_hash()

        async with self._sf() as s:
            async with s.begin():
                stmt = select(PageORM).where(
                    PageORM.project_id == str(page.project_id),
                    PageORM.slug == page.slug,
                )
                row = (await s.execute(stmt)).scalar_one_or_none()
                now = utcnow()
                changed_version: int | None = None

                if row is None:
                    # 新建
                    row = PageORM(
                        id=str(page.id),
                        project_id=str(page.project_id),
                        slug=page.slug,
                        type=page.type,
                        title=page.title,
                        body=page.body,
                        frontmatter=page.frontmatter,
                        weight=_effective_weight(page.frontmatter),
                        content_hash=content_hash,
                        version=1,
                        created_at=page.created_at or now,
                        updated_at=now,
                        deleted_at=None,
                    )
                    s.add(row)
                    changed_version = 1
                else:
                    # 乐观锁:期望版本与当前不符 → 冲突(他人已改)
                    if expected_version is not None and row.version != expected_version:
                        raise ConflictError(row.version)
                    # 内容变了才 bump version + 更新;否则只复活(若曾软删)
                    if row.content_hash != content_hash:
                        row.type = page.type
                        row.title = page.title
                        row.body = page.body
                        row.frontmatter = page.frontmatter
                        row.weight = _effective_weight(page.frontmatter)
                        row.content_hash = content_hash
                        row.version += 1
                        row.updated_at = now
                        changed_version = row.version
                    row.deleted_at = None  # upsert 视为「存在」,撤销软删

                # 内容有变更则记一条历史版本(审计 / 回滚)
                if changed_version is not None:
                    s.add(
                        PageRevisionORM(
                            id=str(uuid4()),
                            page_id=row.id,
                            version=changed_version,
                            title=row.title,
                            body=row.body,
                            frontmatter=row.frontmatter,
                            editor=editor,
                            reason=reason,
                            created_at=now,
                        )
                    )

            # begin() 块已提交;expire_on_commit=False,可直接读
            return _to_domain(row)

    async def list_revisions(self, project_id: UUID, page_id: UUID) -> list[PageRevision]:
        async with self._sf() as s:
            stmt = (
                select(PageRevisionORM)
                .where(PageRevisionORM.page_id == str(page_id))
                .order_by(PageRevisionORM.version.desc())
            )
            rows = (await s.execute(stmt)).scalars().all()
            return [_revision_to_domain(r) for r in rows]

    async def get_revision(
        self, project_id: UUID, page_id: UUID, version: int
    ) -> PageRevision | None:
        async with self._sf() as s:
            stmt = select(PageRevisionORM).where(
                PageRevisionORM.page_id == str(page_id),
                PageRevisionORM.version == version,
            )
            row = (await s.execute(stmt)).scalar_one_or_none()
            return _revision_to_domain(row) if row else None

    async def get_page(self, project_id: UUID, slug: str) -> Page | None:
        async with self._sf() as s:
            stmt = select(PageORM).where(
                PageORM.project_id == str(project_id),
                PageORM.slug == slug,
                PageORM.deleted_at.is_(None),
            )
            row = (await s.execute(stmt)).scalar_one_or_none()
            return _to_domain(row) if row else None

    async def get_page_by_id(self, project_id: UUID, page_id: UUID) -> Page | None:
        async with self._sf() as s:
            row = await s.get(PageORM, str(page_id))
            if row is None or row.project_id != str(project_id) or row.deleted_at is not None:
                return None
            return _to_domain(row)

    async def keyword_search(
        self,
        project_id: UUID,
        query: str,
        limit: int,
        min_weight: float = 0.0,
        exact_query: str | None = None,
    ) -> list[ScoredPage]:
        """关键词检索。

        - 逐 token 召回(中文 bigram / ASCII 词);这部分保证“召回”。
        - **整段精准匹配加权**:用 `exact_query`(通常是用户原始 query,未被改写打散)做连续子串匹配,
          标题完全相等 > 整段在标题 > 整段在正文,分数远超碎片累加 → 精准命中稳居前列。
        - **标识符锚点**:查询里长度≥4、含字母的 ASCII token 命中标题/slug 时强加权；
          显式点名 benchmark/gameserver 等资产标识应压过普通语义相关页。
          token 把词拆碎是为召回,精准匹配则把“整段命中”的页重新顶上来,二者互补。
        """
        tokens = tokenize(query)
        # 精准匹配锚:优先用原始 query(改写前),回退到 query 本身;太短(<2)不做整段匹配,避免噪声
        eq = (exact_query if exact_query is not None else query).strip().lower()
        do_exact = len(eq) >= 2
        if not tokens and not do_exact:
            return []
        async with self._sf() as s:
            # 候选获取分三路合并,避免"无序 limit 把最相关结果(含精确表)随机截断":
            #   ① 整段精准匹配:单独查、必纳入(命中通常极少);
            #   ② 标题命中任一 token:表名搜索里标题命中最相关,优先;
            #   ③ 正文命中任一 token:补召回(可能海量,限量)。
            base = [PageORM.project_id == str(project_id), PageORM.deleted_at.is_(None)]
            if min_weight > 0:
                base.append(PageORM.weight >= min_weight)   # 硬阈值下推 SQL

            rows_by_id: dict = {}

            async def _collect(extra, lim: int) -> None:
                # 按权重降序 + id 兜底排序:候选集**确定**(同查询同结果,消除无序 limit 的随机性),
                # 且优先纳入高重要度页(避免相关的高权页被随机截断丢掉)。
                stmt = (
                    select(PageORM)
                    .where(*base, extra)
                    .order_by(PageORM.weight.desc(), PageORM.id)
                    .limit(lim)
                )
                for r in (await s.execute(stmt)).scalars().all():
                    rows_by_id.setdefault(r.id, r)

            if do_exact:
                await _collect(or_(PageORM.title.ilike(f"%{eq}%"), PageORM.body.ilike(f"%{eq}%")), 500)
            if tokens:
                await _collect(or_(*[PageORM.title.ilike(f"%{t}%") for t in tokens]), 1000)
                await _collect(or_(*[PageORM.body.ilike(f"%{t}%") for t in tokens]), 1000)
            rows = list(rows_by_id.values())

        scored: list[ScoredPage] = []
        for row in rows:
            title_l = (row.title or "").lower()
            body_l = (row.body or "").lower()
            score = 0.0
            for t in tokens:
                if t in title_l:
                    score += 3.0   # 标题命中权重高
                if t in body_l:
                    score += 1.0
                # 明确资产标识(identity)优先于页面权威性(authority)。排除纯数字，避免日期年份
                # 变成强锚；短词(如 dau)也不算，防常见业务词误触。
                if len(t) >= 4 and any("a" <= ch <= "z" for ch in t) and t in title_l:
                    score += 50.0
            # 整段精准匹配加权(压倒碎片累加):标题相等 ≫ 整段在标题 > 整段在正文
            if do_exact:
                if title_l == eq:
                    score += 1000.0
                elif eq in title_l:
                    score += 100.0
                elif eq in body_l:
                    score += 20.0
            if score > 0:
                # 重要度折进关键词分:核心表名次当场就靠前(权重=1 时不变)
                score *= row.weight if row.weight is not None else 1.0
                scored.append(ScoredPage(page=_to_domain(row), score=score))
        scored.sort(key=lambda sp: sp.score, reverse=True)
        return scored[:limit]

    # ── Edge ──
    async def set_page_edges(
        self, project_id: UUID, from_id: UUID, to_slugs: list[str]
    ) -> None:
        # 去重 + 清洗(空/空白丢弃),保持出现顺序
        seen: set[str] = set()
        rows: list[dict] = []
        for slug in to_slugs:
            slug = (slug or "").strip()
            if not slug or slug in seen:
                continue
            seen.add(slug)
            rows.append(
                {
                    "project_id": str(project_id),
                    "from_id": str(from_id),
                    "to_slug": slug,
                    "to_id": None,
                }
            )
        async with self._sf() as s:
            async with s.begin():
                await s.execute(
                    delete(EdgeORM).where(
                        EdgeORM.project_id == str(project_id),
                        EdgeORM.from_id == str(from_id),
                    )
                )
                if rows:
                    # 幂等插入:并发 ingest 同一页时 delete-then-insert 会竞态
                    # (两个事务各基于自身快照删旧行,谁都没删掉对方刚插的新行),
                    # ON CONFLICT DO NOTHING 容忍另一个事务已抢先插入同名边,避免唯一键冲突。
                    stmt = _edge_insert(s.bind).values(rows).on_conflict_do_nothing()
                    await s.execute(stmt)

    async def list_edges(self, project_id: UUID) -> list[Edge]:
        async with self._sf() as s:
            rows = (
                await s.execute(
                    select(EdgeORM).where(EdgeORM.project_id == str(project_id))
                )
            ).scalars().all()
            return [
                Edge(
                    project_id=UUID(r.project_id),
                    from_id=UUID(r.from_id),
                    to_slug=r.to_slug,
                    to_id=UUID(r.to_id) if r.to_id else None,
                )
                for r in rows
            ]

    # ── Chat ──
    async def create_conversation(self, conversation: Conversation) -> Conversation:
        async with self._sf() as s:
            async with s.begin():
                s.add(
                    ConversationORM(
                        id=str(conversation.id),
                        project_id=str(conversation.project_id),
                        owner_uid=conversation.owner_uid,
                        title=conversation.title,
                        created_at=conversation.created_at,
                        updated_at=conversation.updated_at,
                    )
                )
            return conversation

    async def get_conversation(
        self, project_id: UUID, conversation_id: UUID
    ) -> Conversation | None:
        async with self._sf() as s:
            row = await s.get(ConversationORM, str(conversation_id))
            if row is None or row.project_id != str(project_id):
                return None
            return Conversation(
                id=UUID(row.id),
                project_id=UUID(row.project_id),
                owner_uid=row.owner_uid,
                title=row.title,
                created_at=row.created_at,
                updated_at=row.updated_at,
            )

    async def list_conversations(
        self, project_id: UUID, owner_uid: str | None = None
    ) -> list[Conversation]:
        async with self._sf() as s:
            stmt = select(ConversationORM).where(ConversationORM.project_id == str(project_id))
            if owner_uid is not None:
                # 当前用户的,或历史无主对话(owner_uid 为空)
                stmt = stmt.where(
                    or_(ConversationORM.owner_uid == owner_uid, ConversationORM.owner_uid.is_(None))
                )
            stmt = stmt.order_by(ConversationORM.updated_at.desc())
            rows = (await s.execute(stmt)).scalars().all()
            return [
                Conversation(
                    id=UUID(r.id),
                    project_id=UUID(r.project_id),
                    owner_uid=r.owner_uid,
                    title=r.title,
                    created_at=r.created_at,
                    updated_at=r.updated_at,
                )
                for r in rows
            ]

    async def rename_conversation(
        self, project_id: UUID, conversation_id: UUID, title: str
    ) -> Conversation | None:
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(ConversationORM, str(conversation_id))
                if row is None or row.project_id != str(project_id):
                    return None
                row.title = title
                row.updated_at = utcnow()
            return Conversation(
                id=UUID(row.id),
                project_id=UUID(row.project_id),
                owner_uid=row.owner_uid,
                title=row.title,
                created_at=row.created_at,
                updated_at=row.updated_at,
            )

    async def delete_conversation(self, project_id: UUID, conversation_id: UUID) -> bool:
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(ConversationORM, str(conversation_id))
                if row is None or row.project_id != str(project_id):
                    return False
                # messages 表无 FK 级联,先手动删消息再删对话
                await s.execute(
                    delete(MessageORM).where(MessageORM.conversation_id == str(conversation_id))
                )
                await s.delete(row)
            return True

    async def add_message(self, message: Message) -> Message:
        async with self._sf() as s:
            async with s.begin():
                s.add(
                    MessageORM(
                        id=str(message.id),
                        conversation_id=str(message.conversation_id),
                        role=message.role,
                        content=message.content,
                        references=message.references,
                        created_at=message.created_at,
                    )
                )
                # 触达对话的 updated_at,便于按最近排序
                conv = await s.get(ConversationORM, str(message.conversation_id))
                if conv is not None:
                    conv.updated_at = utcnow()
            return message

    async def list_messages(self, conversation_id: UUID) -> list[Message]:
        async with self._sf() as s:
            stmt = (
                select(MessageORM)
                .where(MessageORM.conversation_id == str(conversation_id))
                .order_by(MessageORM.created_at.asc())
            )
            rows = (await s.execute(stmt)).scalars().all()
            return [
                Message(
                    id=UUID(r.id),
                    conversation_id=UUID(r.conversation_id),
                    role=r.role,
                    content=r.content,
                    references=r.references or [],
                    created_at=r.created_at,
                )
                for r in rows
            ]

    # ── 用户画像（自进化③）──
    @staticmethod
    def _profile_to_domain(row: UserProfileORM) -> UserProfile:
        return UserProfile(
            id=UUID(row.id),
            project_id=UUID(row.project_id),
            owner_uid=row.owner_uid,
            role=row.role or "",
            domains=list(row.domains or []),
            terms=list(row.terms or []),
            style=row.style or "",
            tentative=dict(row.tentative or {}),
            enabled=row.enabled,
            locked_fields=list(row.locked_fields or []),
            version=row.version,
            source_cursor=row.source_cursor or "",
            updated_at=row.updated_at,
            updated_by=row.updated_by or "profiler",
        )

    async def get_user_profile(
        self, project_id: UUID, owner_uid: str
    ) -> UserProfile | None:
        async with self._sf() as s:
            stmt = select(UserProfileORM).where(
                UserProfileORM.project_id == str(project_id),
                UserProfileORM.owner_uid == owner_uid,
            )
            row = (await s.execute(stmt)).scalars().first()
            return self._profile_to_domain(row) if row is not None else None

    async def upsert_user_profile(self, profile: UserProfile) -> UserProfile:
        async with self._sf() as s:
            async with s.begin():
                stmt = select(UserProfileORM).where(
                    UserProfileORM.project_id == str(profile.project_id),
                    UserProfileORM.owner_uid == profile.owner_uid,
                )
                row = (await s.execute(stmt)).scalars().first()
                if row is None:
                    s.add(
                        UserProfileORM(
                            id=str(profile.id),
                            project_id=str(profile.project_id),
                            owner_uid=profile.owner_uid,
                            role=profile.role,
                            domains=profile.domains,
                            terms=profile.terms,
                            style=profile.style,
                            tentative=profile.tentative,
                            enabled=profile.enabled,
                            locked_fields=profile.locked_fields,
                            version=profile.version,
                            source_cursor=profile.source_cursor,
                            updated_at=profile.updated_at,
                            updated_by=profile.updated_by,
                        )
                    )
                else:
                    row.role = profile.role
                    row.domains = profile.domains
                    row.terms = profile.terms
                    row.style = profile.style
                    row.tentative = profile.tentative
                    row.enabled = profile.enabled
                    row.locked_fields = profile.locked_fields
                    row.version = profile.version
                    row.source_cursor = profile.source_cursor
                    row.updated_at = profile.updated_at
                    row.updated_by = profile.updated_by
                    profile.id = UUID(row.id)   # 保持返回对象与库行一致
            return profile

    async def list_user_profiles(self, project_id: UUID) -> list[UserProfile]:
        async with self._sf() as s:
            stmt = select(UserProfileORM).where(
                UserProfileORM.project_id == str(project_id)
            )
            rows = (await s.execute(stmt)).scalars().all()
            return [self._profile_to_domain(r) for r in rows]

    async def list_pages(self, project_id: UUID, f: PageFilter) -> list[Page]:
        async with self._sf() as s:
            stmt = select(PageORM).where(PageORM.project_id == str(project_id))
            if not f.include_deleted:
                stmt = stmt.where(PageORM.deleted_at.is_(None))
            if f.type:
                stmt = stmt.where(PageORM.type == f.type)
            if f.q:
                # 后端关键词搜索:title / slug 任一模糊命中(大小写不敏感)
                like = f"%{f.q}%"
                stmt = stmt.where(or_(PageORM.title.ilike(like), PageORM.slug.ilike(like)))
            stmt = stmt.order_by(PageORM.updated_at.desc()).limit(f.limit).offset(f.offset)
            rows = (await s.execute(stmt)).scalars().all()
            return [_to_domain(r) for r in rows]

    async def delete_page(self, project_id: UUID, page_id: UUID) -> DeletedCascade:
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(PageORM, str(page_id))
                if row is None or row.project_id != str(project_id):
                    return DeletedCascade(page_id=page_id, backlink_page_ids=[])

                # 反向链接:哪些页指向了这一页(M1 edges 可能尚未填充 → 多为空)
                back_stmt = select(EdgeORM.from_id).where(
                    EdgeORM.project_id == str(project_id),
                    EdgeORM.to_id == str(page_id),
                )
                backlinks = [UUID(x) for x in (await s.execute(back_stmt)).scalars().all()]

                # 软删除
                row.deleted_at = utcnow()

            return DeletedCascade(page_id=page_id, backlink_page_ids=backlinks)

    # ── Source ──
    async def create_source(self, source: Source) -> Source:
        async with self._sf() as s:
            async with s.begin():
                row = SourceORM(
                    id=str(source.id),
                    project_id=str(source.project_id),
                    filename=source.filename,
                    object_key=source.object_key,
                    hash=source.hash,
                    size_bytes=source.size_bytes,
                    scan_key=source.scan_key,
                    created_at=source.created_at,
                    ingested_at=source.ingested_at,
                )
                s.add(row)
            return _source_to_domain(row)

    async def get_source(self, project_id: UUID, source_id: UUID) -> Source | None:
        async with self._sf() as s:
            row = await s.get(SourceORM, str(source_id))
            if row is None or row.project_id != str(project_id):
                return None
            return _source_to_domain(row)

    async def get_source_by_hash(self, project_id: UUID, content_hash: str) -> Source | None:
        async with self._sf() as s:
            stmt = select(SourceORM).where(
                SourceORM.project_id == str(project_id),
                SourceORM.hash == content_hash,
            )
            row = (await s.execute(stmt)).scalar_one_or_none()
            return _source_to_domain(row) if row else None

    async def get_source_by_object_key(self, project_id: UUID, object_key: str) -> Source | None:
        async with self._sf() as s:
            stmt = select(SourceORM).where(
                SourceORM.project_id == str(project_id),
                SourceORM.object_key == object_key,
            )
            row = (await s.execute(stmt)).scalar_one_or_none()
            return _source_to_domain(row) if row else None

    async def get_source_by_scan_key(self, project_id: UUID, scan_key: str) -> Source | None:
        async with self._sf() as s:
            stmt = select(SourceORM).where(
                SourceORM.project_id == str(project_id),
                SourceORM.scan_key == scan_key,
            )
            row = (await s.execute(stmt)).scalar_one_or_none()
            return _source_to_domain(row) if row else None

    async def list_sources(
        self,
        project_id: UUID,
        limit: int = 100,
        offset: int = 0,
        filename: str | None = None,
    ) -> list[Source]:
        async with self._sf() as s:
            where = [SourceORM.project_id == str(project_id)]
            kw = (filename or "").strip()
            if kw:
                # 文件名子串过滤(不区分大小写);转义 LIKE 通配符避免 %/_ 被当模式
                pat = kw.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
                where.append(SourceORM.filename.ilike(f"%{pat}%", escape="\\"))
            stmt = (
                select(SourceORM)
                .where(*where)
                # 新上传排在最前;id 作次级键保证同一时间戳下分页稳定不重不漏
                .order_by(SourceORM.created_at.desc().nullslast(), SourceORM.id)
                .limit(limit)
                .offset(offset)
            )
            rows = (await s.execute(stmt)).scalars().all()
            return [_source_to_domain(r) for r in rows]

    async def mark_source_ingested(self, project_id: UUID, source_id: UUID) -> None:
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(SourceORM, str(source_id))
                if row is not None and row.project_id == str(project_id):
                    row.ingested_at = utcnow()

    # ── 配额计量(按 owner_uid 跨其名下项目聚合)──
    async def count_projects(self, owner_uid: str) -> int:
        async with self._sf() as s:
            stmt = select(func.count()).select_from(ProjectORM).where(
                ProjectORM.owner_uid == owner_uid
            )
            return int((await s.execute(stmt)).scalar() or 0)

    async def count_pages(self, owner_uid: str) -> int:
        async with self._sf() as s:
            stmt = select(func.count()).select_from(PageORM).where(
                PageORM.project_id.in_(_owned_projects_subq(owner_uid)),
                PageORM.deleted_at.is_(None),
            )
            return int((await s.execute(stmt)).scalar() or 0)

    async def sum_source_bytes(self, owner_uid: str) -> int:
        async with self._sf() as s:
            stmt = select(func.coalesce(func.sum(SourceORM.size_bytes), 0)).where(
                SourceORM.project_id.in_(_owned_projects_subq(owner_uid))
            )
            return int((await s.execute(stmt)).scalar() or 0)

    async def get_llm_chars(self, owner_uid: str) -> int:
        async with self._sf() as s:
            row = await s.get(UsageCounterORM, owner_uid)
            return int(row.llm_chars) if row else 0

    async def add_llm_chars(self, owner_uid: str, n: int) -> None:
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(UsageCounterORM, owner_uid)
                if row is None:
                    s.add(UsageCounterORM(owner_uid=owner_uid, llm_chars=n))
                else:
                    row.llm_chars = (row.llm_chars or 0) + n

    # ── Job ──
    async def create_job(self, job: Job) -> Job:
        async with self._sf() as s:
            async with s.begin():
                row = JobORM(
                    id=str(job.id),
                    project_id=str(job.project_id),
                    type=job.type,
                    status=job.status.value,
                    payload=job.payload,
                    detail=job.detail,
                    result=job.result,
                    error=job.error,
                    created_at=job.created_at,
                    updated_at=job.updated_at,
                )
                s.add(row)
            return _job_to_domain(row)

    async def get_job(self, job_id: UUID) -> Job | None:
        async with self._sf() as s:
            row = await s.get(JobORM, str(job_id))
            return _job_to_domain(row) if row else None

    async def update_job(
        self,
        job_id: UUID,
        *,
        status: JobStatus | None = None,
        detail: str | None = None,
        result: dict | None = None,
        error: str | None = None,
    ) -> Job | None:
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(JobORM, str(job_id))
                if row is None:
                    return None
                if status is not None:
                    row.status = status.value
                if detail is not None:
                    row.detail = detail
                if result is not None:
                    row.result = result
                if error is not None:
                    row.error = error
                row.updated_at = utcnow()
            return _job_to_domain(row)

    async def list_jobs(self, project_id: UUID, limit: int = 100, offset: int = 0) -> list[Job]:
        async with self._sf() as s:
            stmt = (
                select(JobORM)
                .where(JobORM.project_id == str(project_id))
                # id 作次级排序键,保证同一 created_at 下分页结果稳定不重不漏
                .order_by(JobORM.created_at.desc(), JobORM.id.desc())
                .limit(limit)
                .offset(offset)
            )
            rows = (await s.execute(stmt)).scalars().all()
            return [_job_to_domain(r) for r in rows]

    # ── Review ──
    async def create_review(self, review: ReviewItem) -> ReviewItem:
        async with self._sf() as s:
            async with s.begin():
                row = ReviewItemORM(
                    id=str(review.id),
                    project_id=str(review.project_id),
                    type=review.type,
                    title=review.title,
                    description=review.description,
                    options=review.options,
                    search_queries=review.search_queries,
                    pages=review.pages,
                    source_id=str(review.source_id) if review.source_id else None,
                    status=review.status.value,
                    resolved_action=review.resolved_action,
                    created_at=review.created_at,
                    updated_at=review.updated_at,
                )
                s.add(row)
            return _review_to_domain(row)

    async def get_review(self, project_id: UUID, review_id: UUID) -> ReviewItem | None:
        async with self._sf() as s:
            row = await s.get(ReviewItemORM, str(review_id))
            if row is None or row.project_id != str(project_id):
                return None
            return _review_to_domain(row)

    async def list_reviews(
        self, project_id: UUID, status: ReviewStatus | None = None
    ) -> list[ReviewItem]:
        async with self._sf() as s:
            stmt = select(ReviewItemORM).where(ReviewItemORM.project_id == str(project_id))
            if status is not None:
                stmt = stmt.where(ReviewItemORM.status == status.value)
            stmt = stmt.order_by(ReviewItemORM.created_at.desc())
            rows = (await s.execute(stmt)).scalars().all()
            return [_review_to_domain(r) for r in rows]

    async def resolve_review(
        self, project_id: UUID, review_id: UUID, action: str
    ) -> ReviewItem | None:
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(ReviewItemORM, str(review_id))
                if row is None or row.project_id != str(project_id):
                    return None
                row.status = ReviewStatus.resolved.value
                row.resolved_action = action
                row.updated_at = utcnow()
            return _review_to_domain(row)

    # ── 动态 pipeline:prompt_template ──
    async def get_active_prompt(
        self, project_id: UUID, key: str, category: str = "pipeline"
    ) -> PromptTemplate | None:
        """解析 active prompt:项目 active → 全局(project_id NULL)active → None。按 category 限定。"""
        async with self._sf() as s:
            for pid in (str(project_id), None):
                cond = (
                    PromptTemplateORM.project_id == pid
                    if pid is not None
                    else PromptTemplateORM.project_id.is_(None)
                )
                row = (
                    await s.execute(
                        select(PromptTemplateORM)
                        .where(
                            cond,
                            PromptTemplateORM.category == category,
                            PromptTemplateORM.key == key,
                            PromptTemplateORM.active.is_(True),
                        )
                        .order_by(PromptTemplateORM.version.desc())
                        .limit(1)
                    )
                ).scalar_one_or_none()
                if row is not None:
                    return _prompt_to_domain(row)
            return None

    async def upsert_prompt(
        self,
        project_id: UUID,
        key: str,
        body: str,
        notes: str = "",
        created_by: str | None = None,
        category: str = "pipeline",
    ) -> PromptTemplate:
        """落新 version 并置 active(同 (project,category,key) 其余版本置非 active)。"""
        async with self._sf() as s:
            async with s.begin():
                rows = (
                    await s.execute(
                        select(PromptTemplateORM).where(
                            PromptTemplateORM.project_id == str(project_id),
                            PromptTemplateORM.category == category,
                            PromptTemplateORM.key == key,
                        )
                    )
                ).scalars().all()
                next_ver = max((r.version for r in rows), default=0) + 1
                for r in rows:
                    r.active = False
                row = PromptTemplateORM(
                    id=str(uuid4()),
                    project_id=str(project_id),
                    category=category,
                    key=key,
                    version=next_ver,
                    body=body,
                    active=True,
                    notes=notes or "",
                    created_by=created_by,
                    created_at=utcnow(),
                )
                s.add(row)
            return _prompt_to_domain(row)

    async def activate_prompt(
        self, project_id: UUID, key: str, version: int, category: str = "pipeline"
    ) -> PromptTemplate | None:
        """A/B 切版本:把指定 version 置 active,其余置非 active。"""
        async with self._sf() as s:
            async with s.begin():
                rows = (
                    await s.execute(
                        select(PromptTemplateORM).where(
                            PromptTemplateORM.project_id == str(project_id),
                            PromptTemplateORM.category == category,
                            PromptTemplateORM.key == key,
                        )
                    )
                ).scalars().all()
                target = None
                for r in rows:
                    r.active = r.version == version
                    if r.version == version:
                        target = r
            return _prompt_to_domain(target) if target is not None else None

    # ── 动态 pipeline:pipeline_recipe ──
    async def get_recipe(self, project_id: UUID, name: str) -> PipelineRecipe | None:
        """解析 active recipe:项目 active → 全局 active → None。"""
        async with self._sf() as s:
            for pid in (str(project_id), None):
                cond = (
                    PipelineRecipeORM.project_id == pid
                    if pid is not None
                    else PipelineRecipeORM.project_id.is_(None)
                )
                row = (
                    await s.execute(
                        select(PipelineRecipeORM)
                        .where(cond, PipelineRecipeORM.name == name, PipelineRecipeORM.active.is_(True))
                        .order_by(PipelineRecipeORM.version.desc())
                        .limit(1)
                    )
                ).scalar_one_or_none()
                if row is not None:
                    return _recipe_to_domain(row)
            return None

    async def upsert_recipe(
        self, project_id: UUID, name: str, spec: dict, created_by: str | None = None
    ) -> PipelineRecipe:
        """落新 version 并置 active(同 (project,name) 其余版本置非 active)。"""
        async with self._sf() as s:
            async with s.begin():
                rows = (
                    await s.execute(
                        select(PipelineRecipeORM).where(
                            PipelineRecipeORM.project_id == str(project_id),
                            PipelineRecipeORM.name == name,
                        )
                    )
                ).scalars().all()
                next_ver = max((r.version for r in rows), default=0) + 1
                for r in rows:
                    r.active = False
                row = PipelineRecipeORM(
                    id=str(uuid4()),
                    project_id=str(project_id),
                    name=name,
                    version=next_ver,
                    spec=spec,
                    active=True,
                    created_by=created_by,
                    created_at=utcnow(),
                )
                s.add(row)
            return _recipe_to_domain(row)

    # ── 动态 pipeline:source_connection(db-introspect 等取源连接)──
    async def create_connection(self, conn: SourceConnection) -> SourceConnection:
        async with self._sf() as s:
            async with s.begin():
                row = SourceConnectionORM(
                    id=str(conn.id),
                    project_id=str(conn.project_id),
                    provider=conn.provider,
                    config=conn.config,
                    secret_ref=conn.secret_ref,
                    scan_interval_min=conn.scan_interval_min,
                    created_at=conn.created_at or utcnow(),
                )
                s.add(row)
            return _connection_to_domain(row)

    async def list_connections(self, project_id: UUID) -> list[SourceConnection]:
        async with self._sf() as s:
            rows = (
                await s.execute(
                    select(SourceConnectionORM)
                    .where(SourceConnectionORM.project_id == str(project_id))
                    .order_by(SourceConnectionORM.created_at.desc().nullslast())
                )
            ).scalars().all()
            return [_connection_to_domain(r) for r in rows]

    async def get_connection(self, project_id: UUID, conn_id: UUID) -> SourceConnection | None:
        async with self._sf() as s:
            row = await s.get(SourceConnectionORM, str(conn_id))
            if row is None or row.project_id != str(project_id):
                return None
            return _connection_to_domain(row)

    async def delete_connection(self, project_id: UUID, conn_id: UUID) -> bool:
        async with self._sf() as s:
            async with s.begin():
                row = await s.get(SourceConnectionORM, str(conn_id))
                if row is None or row.project_id != str(project_id):
                    return False
                await s.delete(row)
            return True
