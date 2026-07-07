"""Pages REST API 端到端测试。"""

from __future__ import annotations

from uuid import uuid4

import pytest_asyncio


@pytest_asyncio.fixture
async def project(client) -> str:
    """先建一个项目,返回其 id(页面挂在项目下)。"""
    r = await client.post("/api/v1/projects", json={"name": "pg"})
    return r.json()["id"]


async def test_upsert_get_page(client, project):
    r = await client.put(
        f"/api/v1/projects/{project}/pages/openai",
        json={"type": "entity", "title": "OpenAI", "body": "# OpenAI", "frontmatter": {"tags": ["ai"]}},
    )
    assert r.status_code == 200
    data = r.json()
    assert data["slug"] == "openai"
    assert data["version"] == 1
    assert data["content_hash"]

    g = await client.get(f"/api/v1/projects/{project}/pages/openai")
    assert g.status_code == 200
    assert g.json()["title"] == "OpenAI"


async def test_upsert_updates_version(client, project):
    await client.put(f"/api/v1/projects/{project}/pages/x",
                     json={"type": "concept", "title": "X", "body": "v1"})
    r2 = await client.put(f"/api/v1/projects/{project}/pages/x",
                          json={"type": "concept", "title": "X", "body": "v2"})
    assert r2.json()["version"] == 2


async def test_list_pages_filter(client, project):
    await client.put(f"/api/v1/projects/{project}/pages/a",
                     json={"type": "entity", "title": "A"})
    await client.put(f"/api/v1/projects/{project}/pages/b",
                     json={"type": "concept", "title": "B"})
    r = await client.get(f"/api/v1/projects/{project}/pages", params={"type": "entity"})
    assert r.status_code == 200
    assert [p["slug"] for p in r.json()] == ["a"]


async def test_delete_page(client, project):
    await client.put(f"/api/v1/projects/{project}/pages/d",
                     json={"type": "entity", "title": "D"})
    d = await client.delete(f"/api/v1/projects/{project}/pages/d")
    assert d.status_code == 200
    g = await client.get(f"/api/v1/projects/{project}/pages/d")
    assert g.status_code == 404


async def test_upsert_to_missing_project_404(client):
    r = await client.put(
        f"/api/v1/projects/{uuid4()}/pages/x",
        json={"type": "entity", "title": "X"},
    )
    assert r.status_code == 404


async def test_get_missing_page_404(client, project):
    r = await client.get(f"/api/v1/projects/{project}/pages/nope")
    assert r.status_code == 404
