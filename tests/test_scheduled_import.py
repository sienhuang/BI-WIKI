"""定时导入:扫前缀 → 导入新对象 → 去重(已导入跳过)。"""

from __future__ import annotations

import asyncio

import pytest_asyncio

from app.domain.models import Project
from app.services.ingest.runner import IngestJobRunner
from app.services.scheduled_import import scan_project


class FakeLLM:
    def __init__(self, gen):
        self.gen = gen

    async def __call__(self, config, messages):
        return self.gen


GEN = "---FILE: wiki/entities/x.md---\n---\ntype: entity\ntitle: X\n---\nbody\n---END FILE---"


@pytest_asyncio.fixture
async def scan_project_row(repo) -> Project:
    return await repo.create_project(
        Project(name="scan", owner_uid="u1", scan_prefix="incoming/", scan_interval_min=5)
    )


async def test_scan_imports_new_and_dedups(repo, store, embedder, vectors, scan_project_row, tmp_path):
    from app.infra.storage.local import LocalObjectStore

    p = scan_project_row
    # 扫描源(独立存储)放文件;主存储用 store(复制目标)
    scan_store = LocalObjectStore(str(tmp_path / "scan_src"))
    await scan_store.put("incoming/a.txt", b"alpha")
    await scan_store.put("incoming/b.pdf", b"%PDF-1.4 fake")
    await scan_store.put("incoming/skip.exe", b"MZ")

    runner = IngestJobRunner(
        repo=repo, store=store, embedder=embedder, vectors=vectors,
        llm_complete_provider=lambda: FakeLLM(GEN),
    )

    async def scan():
        return await scan_project(
            project=p, scan_store=scan_store, main_store=store, repo=repo, runner=runner
        )

    n1 = await scan()
    assert n1 == 2   # a.txt + b.pdf;skip.exe 被过滤

    sources = await repo.list_sources(p.id)
    # scan_key 记原始扫描 key;object_key 已是主存储 key(复制后)
    assert {s.scan_key for s in sources} == {"incoming/a.txt", "incoming/b.pdf"}
    assert all(s.object_key.startswith(f"{p.id}/") for s in sources)
    # 文件确实复制进了主存储
    for s in sources:
        assert await store.exists(s.object_key)

    # 再扫一次:没有新文件 → 0(按 scan_key 去重,不重复下载)
    assert await scan() == 0

    # 放个新文件 → 只导入这一个
    await scan_store.put("incoming/c.md", b"# C")
    n3 = await scan()
    assert n3 == 1

    # 等后台 ingest 任务跑完,避免 teardown drop 表时与其抢锁
    for _ in range(200):
        jobs = await repo.list_jobs(p.id)
        if jobs and all(j.status in ("done", "error") for j in jobs):
            break
        await asyncio.sleep(0.02)


async def test_patch_sets_scan_config(client):
    pid = (await client.post("/api/v1/projects", json={"name": "p"})).json()["id"]
    r = await client.patch(
        f"/api/v1/projects/{pid}", json={"scan_prefix": "drop/x/", "scan_interval_min": 10}
    )
    assert r.status_code == 200
    assert r.json()["scan_prefix"] == "drop/x/" and r.json()["scan_interval_min"] == 10
