"""对话 + 流式问答路由。

  POST /api/v1/projects/{pid}/conversations              建对话
  GET  /api/v1/projects/{pid}/conversations              列对话
  GET  /api/v1/projects/{pid}/conversations/{cid}/messages   列消息
  POST /api/v1/projects/{pid}/conversations/{cid}/chat   SSE 流式问答
"""

from __future__ import annotations

import json
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from app.api.deps import (
    get_embedder,
    get_llm_complete,
    get_llm_stream,
    get_principal,
    get_repo,
    get_vectors,
    verify_project_access,
)
from app.domain.models import Conversation, Message
from app.domain.repository import WikiRepository
from app.infra.vectors.base import VectorStore
from app.services.auth.base import Principal
from app.services.chat import chat_stream
from app.services.embedding import EmbeddingProvider
from app.services.llm.client import config_from_settings

router = APIRouter(
    prefix="/projects/{project_id}/conversations",
    tags=["chat"],
    dependencies=[Depends(verify_project_access)],
)


class ConversationCreate(BaseModel):
    title: str = "新对话"


class ConversationUpdate(BaseModel):
    title: str


class ChatRequest(BaseModel):
    query: str


async def _require_conversation(
    project_id: UUID, cid: UUID, repo: WikiRepository, principal: Principal
) -> None:
    conv = await repo.get_conversation(project_id, cid)
    if conv is None:
        raise HTTPException(status_code=404, detail="conversation not found")
    # 对话归属隔离:别人的对话即便在同一项目下也不可访问
    if conv.owner_uid is not None and conv.owner_uid != principal.uid:
        raise HTTPException(status_code=403, detail="无权访问该对话")


@router.post("", response_model=Conversation, status_code=201)
async def create_conversation(
    project_id: UUID,
    payload: ConversationCreate,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> Conversation:
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")
    return await repo.create_conversation(
        Conversation(project_id=project_id, owner_uid=principal.uid, title=payload.title)
    )


@router.get("", response_model=list[Conversation])
async def list_conversations(
    project_id: UUID,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> list[Conversation]:
    return await repo.list_conversations(project_id, owner_uid=principal.uid)


@router.patch("/{conversation_id}", response_model=Conversation)
async def rename_conversation(
    project_id: UUID,
    conversation_id: UUID,
    payload: ConversationUpdate,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> Conversation:
    await _require_conversation(project_id, conversation_id, repo, principal)
    conv = await repo.rename_conversation(project_id, conversation_id, payload.title)
    if conv is None:
        raise HTTPException(status_code=404, detail="conversation not found")
    return conv


@router.delete("/{conversation_id}", status_code=204)
async def delete_conversation(
    project_id: UUID,
    conversation_id: UUID,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> None:
    await _require_conversation(project_id, conversation_id, repo, principal)
    await repo.delete_conversation(project_id, conversation_id)


@router.get("/{conversation_id}/messages", response_model=list[Message])
async def list_messages(
    project_id: UUID,
    conversation_id: UUID,
    repo: WikiRepository = Depends(get_repo),
    principal: Principal = Depends(get_principal),
) -> list[Message]:
    await _require_conversation(project_id, conversation_id, repo, principal)
    return await repo.list_messages(conversation_id)


@router.post("/{conversation_id}/chat")
async def chat(
    project_id: UUID,
    conversation_id: UUID,
    payload: ChatRequest,
    repo: WikiRepository = Depends(get_repo),
    vectors: VectorStore = Depends(get_vectors),
    embedder: EmbeddingProvider = Depends(get_embedder),
    llm_stream=Depends(get_llm_stream),
    llm_complete=Depends(get_llm_complete),
    principal: Principal = Depends(get_principal),
) -> StreamingResponse:
    await _require_conversation(project_id, conversation_id, repo, principal)

    async def event_gen():
        async for event in chat_stream(
            repo=repo,
            vectors=vectors,
            embedder=embedder,
            llm_config=config_from_settings(),
            project_id=project_id,
            conversation_id=conversation_id,
            query=payload.query,
            llm_stream=llm_stream,
            llm_complete=llm_complete,
        ):
            yield f"data: {json.dumps(event, ensure_ascii=False)}\n\n"

    return StreamingResponse(event_gen(), media_type="text/event-stream")
