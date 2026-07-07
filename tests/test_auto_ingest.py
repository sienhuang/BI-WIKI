"""自动 ingest:过滤判定 + 上传即触发 + 项目开关。"""

from __future__ import annotations

import asyncio

import pytest_asyncio

from app.services.source_watch import is_ingestable_upload


def test_filter_extensions_and_size():
    assert is_ingestable_upload("a.pdf", 1000) is True
    assert is_ingestable_upload("a.txt", 1000) is True
    assert is_ingestable_upload("a.exe", 1000) is False      # 黑名单扩展
    assert is_ingestable_upload("a.png", 1000) is False      # 不在白名单
    assert is_ingestable_upload(".hidden.txt", 1000) is False  # 隐藏文件
    assert is_ingestable_upload("~$doc.docx", 1000) is False  # glob ~$*
    assert is_ingestable_upload("a.draft.txt", 1000) is False  # glob *.draft.*
    assert is_ingestable_upload("big.pdf", 200 * 1024 * 1024) is False  # 超 100MB


class FakeLLM:
    def __init__(self, responses):
        self.responses, self.calls = responses, 0

    async def __call__(self, config, messages):
        i = self.calls
        self.calls += 1
        return self.responses[i]


GEN = "---FILE: wiki/entities/x.md---\n---\ntype: entity\ntitle: X\n---\nbody\n---END FILE---"


@pytest_asyncio.fixture
async def project_with_auto(client) -> str:
    r = await client.post("/api/v1/projects", json={"name": "auto", "auto_ingest": True})
    return r.json()["id"]


async def test_upload_auto_triggers_ingest(app, client, project_with_auto):
    app.state.llm_complete = FakeLLM(["[分析]", GEN])
    files = {"file": ("note.txt", "讲点东西".encode(), "text/plain")}
    await client.post(f"/api/v1/projects/{project_with_auto}/sources", files=files)

    # 自动排了 ingest 任务,等它跑完
    for _ in range(50):
        await asyncio.sleep(0.02)
        jobs = (await client.get(f"/api/v1/projects/{project_with_auto}/jobs")).json()
        if jobs and jobs[0]["status"] in ("done", "error"):
            assert jobs[0]["status"] == "done"
            break
    else:
        raise AssertionError("自动 ingest 任务没出现/没完成")

    # 页生成了
    g = await client.get(f"/api/v1/projects/{project_with_auto}/pages/x")
    assert g.status_code == 200


async def test_upload_no_auto_when_off(app, client):
    pid = (await client.post("/api/v1/projects", json={"name": "off"})).json()["id"]  # auto_ingest 默认 None→False
    files = {"file": ("note.txt", b"x", "text/plain")}
    await client.post(f"/api/v1/projects/{pid}/sources", files=files)
    await asyncio.sleep(0.1)
    jobs = (await client.get(f"/api/v1/projects/{pid}/jobs")).json()
    assert jobs == []  # 没有自动触发


async def test_patch_toggle_auto_ingest(client):
    pid = (await client.post("/api/v1/projects", json={"name": "p"})).json()["id"]
    r = await client.patch(f"/api/v1/projects/{pid}", json={"auto_ingest": True})
    assert r.status_code == 200 and r.json()["auto_ingest"] is True
