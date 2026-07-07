"""Sources 上传 API 端到端测试。"""

from __future__ import annotations

import pytest_asyncio


@pytest_asyncio.fixture
async def project(client) -> str:
    r = await client.post("/api/v1/projects", json={"name": "src-proj"})
    return r.json()["id"]


async def test_upload_and_extract_text(client, project):
    files = {"file": ("note.txt", "知识库内容 hello".encode(), "text/plain")}
    r = await client.post(f"/api/v1/projects/{project}/sources", files=files)
    assert r.status_code == 201
    src = r.json()
    assert src["filename"] == "note.txt"
    assert src["hash"]

    # 列出
    lst = await client.get(f"/api/v1/projects/{project}/sources")
    assert len(lst.json()) == 1

    # 取抽取文本
    t = await client.get(f"/api/v1/projects/{project}/sources/{src['id']}/text")
    assert t.status_code == 200
    assert "hello" in t.json()["text"]


async def test_upload_dedup_by_hash(client, project):
    files = {"file": ("dup.txt", b"same bytes", "text/plain")}
    r1 = await client.post(f"/api/v1/projects/{project}/sources", files=files)
    files2 = {"file": ("dup.txt", b"same bytes", "text/plain")}
    r2 = await client.post(f"/api/v1/projects/{project}/sources", files=files2)
    assert r1.json()["id"] == r2.json()["id"]  # 同内容 → 同一条 Source

    lst = await client.get(f"/api/v1/projects/{project}/sources")
    assert len(lst.json()) == 1


async def test_upload_to_missing_project_404(client):
    from uuid import uuid4

    files = {"file": ("x.txt", b"x", "text/plain")}
    r = await client.post(f"/api/v1/projects/{uuid4()}/sources", files=files)
    assert r.status_code == 404


async def test_list_sources_filter_by_filename(client, project):
    for name in ("sales_report.csv", "user_profile.json", "sales_2024.csv"):
        await client.post(
            f"/api/v1/projects/{project}/sources",
            files={"file": (name, name.encode(), "text/plain")},
        )

    # 子串匹配 + 不区分大小写
    r = await client.get(
        f"/api/v1/projects/{project}/sources", params={"filename": "SALES"}
    )
    got = {s["filename"] for s in r.json()}
    assert got == {"sales_report.csv", "sales_2024.csv"}

    # 不传过滤 → 全部返回
    r_all = await client.get(f"/api/v1/projects/{project}/sources")
    assert len(r_all.json()) == 3

    # 无命中
    r_none = await client.get(
        f"/api/v1/projects/{project}/sources", params={"filename": "nomatch"}
    )
    assert r_none.json() == []
