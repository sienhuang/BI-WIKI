"""SqlWikiRepository 的 Page CRUD 行为测试。

覆盖:新建、读取、按内容变更 bump version、内容不变不 bump、
按类型过滤列表、软删除后读不到。
"""

from __future__ import annotations

from app.domain.models import Page
from app.domain.repository import PageFilter


async def test_upsert_and_get(repo, project_id):
    p = Page(project_id=project_id, slug="openai", type="entity",
             title="OpenAI", body="# OpenAI\n做 AI 的公司。")
    saved = await repo.upsert_page(p)

    assert saved.content_hash  # 自动算了哈希
    assert saved.version == 1

    got = await repo.get_page(project_id, "openai")
    assert got is not None
    assert got.title == "OpenAI"
    assert got.type == "entity"


async def test_get_missing_returns_none(repo, project_id):
    assert await repo.get_page(project_id, "nope") is None


async def test_upsert_update_bumps_version(repo, project_id):
    await repo.upsert_page(Page(project_id=project_id, slug="x", type="concept",
                                title="X", body="第一版"))
    # 同 slug、内容变化 → version 应 +1
    saved2 = await repo.upsert_page(Page(project_id=project_id, slug="x", type="concept",
                                         title="X", body="第二版"))
    assert saved2.version == 2


async def test_upsert_same_content_no_bump(repo, project_id):
    await repo.upsert_page(Page(project_id=project_id, slug="y", type="concept",
                                title="Y", body="不变的内容"))
    saved2 = await repo.upsert_page(Page(project_id=project_id, slug="y", type="concept",
                                         title="Y", body="不变的内容"))
    assert saved2.version == 1  # 内容相同,不 bump


async def test_list_pages_filter_by_type(repo, project_id):
    await repo.upsert_page(Page(project_id=project_id, slug="a", type="entity", title="A"))
    await repo.upsert_page(Page(project_id=project_id, slug="b", type="entity", title="B"))
    await repo.upsert_page(Page(project_id=project_id, slug="c", type="concept", title="C"))

    entities = await repo.list_pages(project_id, PageFilter(type="entity"))
    assert {p.slug for p in entities} == {"a", "b"}

    all_pages = await repo.list_pages(project_id, PageFilter())
    assert len(all_pages) == 3


async def test_soft_delete(repo, project_id):
    saved = await repo.upsert_page(Page(project_id=project_id, slug="d", type="entity", title="D"))
    cascade = await repo.delete_page(project_id, saved.id)

    assert cascade.page_id == saved.id
    assert await repo.get_page(project_id, "d") is None  # 软删后读不到

    # 但 include_deleted 仍能看到
    incl = await repo.list_pages(project_id, PageFilter(include_deleted=True))
    assert any(p.slug == "d" for p in incl)
