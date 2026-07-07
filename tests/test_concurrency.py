"""并发安全(M10-3):乐观锁冲突 + 修改历史 + 回滚。"""

from __future__ import annotations

import pytest

from app.domain.models import Page
from app.domain.repository import ConflictError


async def test_optimistic_lock_conflict(repo, project_id):
    v1 = await repo.upsert_page(
        Page(project_id=project_id, slug="p", type="concept", title="P", body="v1内容")
    )
    assert v1.version == 1

    # 基于 v1 改 → v2 成功
    v2 = await repo.upsert_page(
        Page(project_id=project_id, slug="p", type="concept", title="P", body="v2内容"),
        expected_version=1,
    )
    assert v2.version == 2

    # 还拿着旧的 v1 再改 → 冲突
    with pytest.raises(ConflictError) as ei:
        await repo.upsert_page(
            Page(project_id=project_id, slug="p", type="concept", title="P", body="v3内容"),
            expected_version=1,
        )
    assert ei.value.current_version == 2


async def test_revisions_recorded(repo, project_id):
    await repo.upsert_page(
        Page(project_id=project_id, slug="p", type="concept", title="P", body="a"),
        editor="userA", reason="manual",
    )
    p = await repo.upsert_page(
        Page(project_id=project_id, slug="p", type="concept", title="P", body="b"),
        editor="userB", reason="manual",
    )
    revs = await repo.list_revisions(project_id, p.id)
    assert [r.version for r in revs] == [2, 1]   # 倒序
    assert revs[0].editor == "userB" and revs[0].body == "b"


async def test_no_revision_when_unchanged(repo, project_id):
    p = await repo.upsert_page(Page(project_id=project_id, slug="p", type="concept", title="P", body="x"))
    # 内容相同 → 不 bump,不记历史
    await repo.upsert_page(Page(project_id=project_id, slug="p", type="concept", title="P", body="x"))
    revs = await repo.list_revisions(project_id, p.id)
    assert len(revs) == 1


async def test_restore_old_revision(repo, project_id):
    p1 = await repo.upsert_page(
        Page(project_id=project_id, slug="p", type="concept", title="P", body="原始内容")
    )
    await repo.upsert_page(
        Page(project_id=project_id, slug="p", type="concept", title="P", body="改坏了")
    )
    # 取回 v1 的内容,作为新版本恢复
    rev = await repo.get_revision(project_id, p1.id, 1)
    restored = await repo.upsert_page(
        Page(project_id=project_id, slug="p", type="concept", title="P", body=rev.body),
        reason="restore",
    )
    assert restored.version == 3 and restored.body == "原始内容"


async def test_api_conflict_returns_409(app, client):
    pid = (await client.post("/api/v1/projects", json={"name": "p"})).json()["id"]
    await client.put(f"/api/v1/projects/{pid}/pages/x",
                     json={"type": "concept", "title": "X", "body": "v1"})
    # 带 expected_version=1 改 → ok(v2)
    r2 = await client.put(f"/api/v1/projects/{pid}/pages/x",
                          json={"type": "concept", "title": "X", "body": "v2", "expected_version": 1})
    assert r2.json()["version"] == 2
    # 再用过期的 expected_version=1 → 409
    r3 = await client.put(f"/api/v1/projects/{pid}/pages/x",
                          json={"type": "concept", "title": "X", "body": "v3", "expected_version": 1})
    assert r3.status_code == 409
