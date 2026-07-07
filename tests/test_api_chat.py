"""Chat API:对话 CRUD + SSE 流式问答(注入 fake 流)。"""

from __future__ import annotations

import json

import pytest_asyncio


async def fake_stream(config, messages):
    yield "你好"
    yield "世界"


@pytest_asyncio.fixture
async def project(client) -> str:
    r = await client.post("/api/v1/projects", json={"name": "chat-proj"})
    return r.json()["id"]


async def test_conversation_crud(client, project):
    c = await client.post(f"/api/v1/projects/{project}/conversations", json={"title": "对话1"})
    assert c.status_code == 201
    cid = c.json()["id"]

    lst = await client.get(f"/api/v1/projects/{project}/conversations")
    assert any(x["id"] == cid for x in lst.json())


async def test_chat_sse_stream(app, client, project):
    app.state.llm_stream = fake_stream

    cid = (await client.post(f"/api/v1/projects/{project}/conversations", json={})).json()["id"]

    events = []
    async with client.stream(
        "POST",
        f"/api/v1/projects/{project}/conversations/{cid}/chat",
        json={"query": "你好吗"},
    ) as resp:
        assert resp.status_code == 200
        async for line in resp.aiter_lines():
            if line.startswith("data:"):
                events.append(json.loads(line[len("data:"):].strip()))

    types = [e["type"] for e in events]
    assert types[0] == "references" and types[-1] == "done"
    answer = "".join(e["text"] for e in events if e["type"] == "token")
    assert answer == "你好世界"

    # 消息已持久化
    msgs = await client.get(f"/api/v1/projects/{project}/conversations/{cid}/messages")
    roles = [m["role"] for m in msgs.json()]
    assert roles == ["user", "assistant"]


async def test_chat_missing_conversation_404(client, project):
    from uuid import uuid4

    r = await client.post(
        f"/api/v1/projects/{project}/conversations/{uuid4()}/chat",
        json={"query": "x"},
    )
    assert r.status_code == 404
