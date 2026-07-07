"""配额(M10-4):用量计量 + 超限拦截 + /usage。"""

from __future__ import annotations

import pytest_asyncio

from app.domain.models import Page, Source
from app.services.auth.dev import DevAuthProvider


async def test_usage_computation(repo, project_id, store):
    # project_id fixture 的项目无 owner;补一个有 owner 的项目 + 页 + 源
    from app.domain.models import Project

    proj = await repo.create_project(Project(name="p", owner_uid="u1"))
    await repo.upsert_page(Page(project_id=proj.id, slug="a", type="entity", title="A", body="x"))
    await repo.create_source(
        Source(project_id=proj.id, filename="f.txt", object_key="k", hash="h", size_bytes=1234)
    )
    await repo.add_llm_chars("u1", 500)

    from app.services.quota import compute_usage

    u = await compute_usage(repo, "u1")
    assert u.projects == 1 and u.pages == 1
    assert u.storage_bytes == 1234 and u.llm_chars == 500


async def test_project_quota_blocks(app, client, monkeypatch):
    from app.config import get_settings

    app.state.auth_provider = DevAuthProvider("quotauser")
    get_settings().quota_max_projects = 1  # 临时把上限设为 1

    r1 = await client.post("/api/v1/projects", json={"name": "one"})
    assert r1.status_code == 201
    r2 = await client.post("/api/v1/projects", json={"name": "two"})
    assert r2.status_code == 403 and "配额" in r2.json()["detail"]

    get_settings().quota_max_projects = 50  # 还原(get_settings 是单例)


async def test_storage_quota_blocks(app, client):
    from app.config import get_settings

    app.state.auth_provider = DevAuthProvider("storuser")
    pid = (await client.post("/api/v1/projects", json={"name": "p"})).json()["id"]
    get_settings().quota_max_storage_mb = 0  # 0MB → 任何上传都超

    files = {"file": ("a.txt", b"hello", "text/plain")}
    r = await client.post(f"/api/v1/projects/{pid}/sources", files=files)
    assert r.status_code == 403

    get_settings().quota_max_storage_mb = 50000


async def test_usage_endpoint(app, client):
    app.state.auth_provider = DevAuthProvider("u-usage")
    await client.post("/api/v1/projects", json={"name": "p"})
    r = await client.get("/api/v1/usage")
    assert r.status_code == 200
    body = r.json()
    assert body["projects"] == 1
    assert "limits" in body and body["limits"]["max_projects"] >= 1
