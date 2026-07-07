"""对话与用户挂钩:同项目下各用户只看/可访问自己的对话。"""

from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

import pytest_asyncio

from app.infra.db.orm import ProjectORM
from app.services.auth.dev import DevAuthProvider


@pytest_asyncio.fixture
async def shared_project(session_factory) -> str:
    """无主项目(owner_uid=None)→ 任何用户都能访问,便于测试对话级隔离。"""
    pid = uuid4()
    async with session_factory() as s:
        async with s.begin():
            s.add(
                ProjectORM(
                    id=str(pid), name="shared", schema_md="", purpose_md="",
                    owner_uid=None, created_at=datetime.now(timezone.utc),
                )
            )
    return str(pid)


async def test_conversation_isolated_by_user(app, client, shared_project):
    # 用户 A 建对话
    app.state.auth_provider = DevAuthProvider("userA")
    a = await client.post(f"/api/v1/projects/{shared_project}/conversations", json={"title": "A的对话"})
    cidA = a.json()["id"]
    assert a.json()["owner_uid"] == "userA"
    listA = await client.get(f"/api/v1/projects/{shared_project}/conversations")
    assert [c["title"] for c in listA.json()] == ["A的对话"]

    # 用户 B:看不到 A 的对话,访问 A 的对话消息被拒
    app.state.auth_provider = DevAuthProvider("userB")
    listB = await client.get(f"/api/v1/projects/{shared_project}/conversations")
    assert listB.json() == []
    msgs = await client.get(f"/api/v1/projects/{shared_project}/conversations/{cidA}/messages")
    assert msgs.status_code == 403

    # B 建自己的对话,只看到自己的
    await client.post(f"/api/v1/projects/{shared_project}/conversations", json={"title": "B的对话"})
    listB2 = await client.get(f"/api/v1/projects/{shared_project}/conversations")
    assert [c["title"] for c in listB2.json()] == ["B的对话"]
