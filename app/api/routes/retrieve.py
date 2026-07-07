"""检索上下文(RAG retrieval)接口 —— 供**外部 agent** 调用。

  POST /api/v1/projects/{pid}/retrieve   {query, limit?, rewrite?}
  → {query, context, references}

只做"检索相关页 → 拼上下文 + 引用",**不调 LLM 生成回答**。外部 agent 拿到 context/references 后
自己决定怎么用(喂给自己的模型、做工具调用等)。与 chat 共用同一套检索链路(改写 + hybrid_search)。
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api.deps import (
    get_embedder,
    get_llm_complete,
    get_repo,
    get_vectors,
    verify_project_access,
)
from app.domain.repository import WikiRepository
from app.infra.vectors.base import VectorStore
from app.services.chat import retrieve_context
from app.services.embedding import EmbeddingProvider
from app.services.llm.client import config_from_settings
from app.services.search.rewrite import rewrite_query

router = APIRouter(
    prefix="/projects/{project_id}",
    tags=["retrieve"],
    dependencies=[Depends(verify_project_access)],
)


class RetrieveRequest(BaseModel):
    query: str
    limit: int = 10              # 取多少页拼上下文
    rewrite: bool | None = None  # None=按后端 env 决定;True=强制改写;False=不改写


class RetrieveResponse(BaseModel):
    query: str                   # 实际用于检索的查询(可能已被改写)
    context: str                 # 拼好的上下文文本(各页正文)
    references: list[dict]       # [{slug, title, type, score}]


@router.post("/retrieve", response_model=RetrieveResponse)
async def retrieve(
    project_id: UUID,
    payload: RetrieveRequest,
    repo: WikiRepository = Depends(get_repo),
    vectors: VectorStore = Depends(get_vectors),
    embedder: EmbeddingProvider = Depends(get_embedder),
    llm_complete=Depends(get_llm_complete),
) -> RetrieveResponse:
    """检索 → 返回上下文 + 引用(不生成回答)。"""
    search_q = payload.query
    if payload.rewrite is not False:   # None(按 env)或 True(强制)才尝试改写
        search_q, _ = await rewrite_query(
            llm_complete=llm_complete, llm_config=config_from_settings(),
            repo=repo, vectors=vectors, embedder=embedder,
            project_id=project_id, query=payload.query, force=bool(payload.rewrite),
        )
    context, refs = await retrieve_context(
        repo=repo, vectors=vectors, embedder=embedder, project_id=project_id,
        query=search_q, exact_query=payload.query, limit=payload.limit,
    )
    return RetrieveResponse(query=search_q, context=context, references=refs)
