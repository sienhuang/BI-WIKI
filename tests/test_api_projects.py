"""Projects REST API 端到端测试。"""

from __future__ import annotations

from uuid import uuid4


async def test_create_and_get_project(client):
    r = await client.post("/api/v1/projects", json={"name": "我的知识库", "purpose_md": "研究 X"})
    assert r.status_code == 201
    data = r.json()
    assert data["name"] == "我的知识库"
    assert data["purpose_md"] == "研究 X"
    pid = data["id"]

    r2 = await client.get(f"/api/v1/projects/{pid}")
    assert r2.status_code == 200
    assert r2.json()["id"] == pid


async def test_list_projects(client):
    await client.post("/api/v1/projects", json={"name": "A"})
    await client.post("/api/v1/projects", json={"name": "B"})
    r = await client.get("/api/v1/projects")
    assert r.status_code == 200
    names = {p["name"] for p in r.json()}
    assert {"A", "B"} <= names


async def test_get_missing_project_404(client):
    r = await client.get(f"/api/v1/projects/{uuid4()}")
    assert r.status_code == 404


async def test_update_project_meta(client):
    """PATCH 改项目名 / 目标描述。"""
    pid = (await client.post("/api/v1/projects", json={"name": "旧名", "purpose_md": "旧描述"})).json()["id"]

    r = await client.patch(f"/api/v1/projects/{pid}", json={"name": "新名", "purpose_md": "新描述"})
    assert r.status_code == 200
    assert r.json()["name"] == "新名"
    assert r.json()["purpose_md"] == "新描述"

    # 只改描述,名字不动
    r = await client.patch(f"/api/v1/projects/{pid}", json={"purpose_md": "只改这个"})
    assert r.status_code == 200
    assert r.json()["name"] == "新名"
    assert r.json()["purpose_md"] == "只改这个"
