"""chat_stream 服务测试:RAG 检索 + 流式 + 消息持久化(全用 fake,不烧 token)。"""

from __future__ import annotations

from uuid import uuid4

import pytest_asyncio

from app.domain.models import Conversation, Page
from app.infra.vectors.base import ChunkVector
from app.services.chat import chat_stream
from app.services.llm.types import LLMConfig


async def fake_stream(config, messages):
    # 把检索到的上下文是否进了 system prompt 暴露出来,便于断言 RAG 生效
    sys = messages[0].content
    yield "答案:"
    yield "celeborn" if "Celeborn" in sys else "无上下文"


@pytest_asyncio.fixture
async def conv(repo, project_id) -> Conversation:
    c = Conversation(project_id=project_id, title="t")
    return await repo.create_conversation(c)


async def test_chat_rag_and_persist(repo, vectors, embedder, project_id, conv):
    # 准备一页 + 它的向量(让检索命中)
    page = await repo.upsert_page(
        Page(project_id=project_id, slug="celeborn", type="entity",
             title="Apache Celeborn", body="远程 shuffle 服务,用于 Spark。")
    )
    vec = (await embedder.embed(["远程 shuffle 服务"]))[0]
    await vectors.upsert_chunks(
        str(project_id), str(page.id),
        [ChunkVector(chunk_index=0, heading="", text="远程 shuffle 服务", vector=vec)],
    )

    events = []
    async for ev in chat_stream(
        repo=repo, vectors=vectors, embedder=embedder, llm_config=LLMConfig(),
        project_id=project_id, conversation_id=conv.id,
        query="什么是 celeborn", llm_stream=fake_stream,
    ):
        events.append(ev)

    types = [e["type"] for e in events]
    assert types[0] == "references"          # 先发引用
    assert "token" in types and types[-1] == "done"

    # 检索命中了 celeborn 页 → 进了引用 + 上下文
    assert any(r["slug"] == "celeborn" for r in events[0]["items"])
    answer = "".join(e["text"] for e in events if e["type"] == "token")
    assert "celeborn" in answer  # 说明上下文确实喂给了 LLM

    # 用户问题 + 助手回答都入库
    msgs = await repo.list_messages(conv.id)
    assert [m.role for m in msgs] == ["user", "assistant"]
    assert msgs[1].references and msgs[1].references[0]["slug"] == "celeborn"


async def test_chat_missing_conversation_still_runs(repo, vectors, embedder, project_id):
    # 没有上下文页时也能跑(回答"无上下文")
    conv = await repo.create_conversation(Conversation(project_id=project_id))
    events = [e async for e in chat_stream(
        repo=repo, vectors=vectors, embedder=embedder, llm_config=LLMConfig(),
        project_id=project_id, conversation_id=conv.id,
        query="随便问", llm_stream=fake_stream,
    )]
    assert events[0]["items"] == []  # 无检索结果
    assert "".join(e.get("text", "") for e in events) == "答案:无上下文"
