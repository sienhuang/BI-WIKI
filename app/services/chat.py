"""检索增强的流式问答(RAG + 流式)。

流程:存用户消息 → 混合检索取相关页 → 拼上下文 → 流式调 LLM → 边流边 yield 事件
→ 存助手消息(含引用)。事件类型:references / token / done / error。

LLM 流式调用通过 llm_stream 注入(默认 client.stream_chat),便于测试用 fake。
"""

from __future__ import annotations

from time import perf_counter
from typing import AsyncIterator, Awaitable, Callable
from uuid import UUID

from app.config import get_settings
from app.domain.models import Message
from app.domain.repository import WikiRepository
from app.infra.logger.timing import StepTimer
from app.infra.vectors.base import VectorStore
from app.services.embedding import EmbeddingProvider
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.profile.profiler import render_profile_block
from app.services.llm.client import complete as default_complete
from app.services.llm.client import stream_chat as default_stream
from app.services.llm.types import ChatMessage, LLMConfig, Role
from app.services.search.hybrid import hybrid_search
from app.services.search.rewrite import rewrite_query

# (config, messages) -> 逐 token 异步流
LlmStream = Callable[[LLMConfig, list[ChatMessage]], AsyncIterator[str]]
# (config, messages) -> 完整回答
LlmComplete = Callable[[LLMConfig, list[ChatMessage]], Awaitable[str]]

_MAX_CONTEXT_PAGES = 10
_MAX_HISTORY = 10


async def _system_prompt(
    repo: WikiRepository, project_id: UUID, context: str, user_profile: str = ""
) -> str:
    """RAG 系统提示。category='chat',key='system' —— 可经 DB 项目级覆盖(在线改)。

    user_profile:自进化③ 用户画像文本(阶段 B)。为空则模板里整段不出现,行为同旧。
    """
    return await PromptRegistry(repo).render(
        project_id, "system", {"context": context, "user_profile": user_profile}, "chat"
    )


async def _profile_text(
    repo: WikiRepository, project_id: UUID, conversation_id: UUID
) -> str:
    """按会话主人取画像并渲染成注入文本。受 profile_inject_enabled 门控;失败/未开→空串。

    阶段 B「初步」:注入发生在流式问答链路;eval 的 answer_once 不走这里,基线保持纯净。
    """
    s = get_settings()
    if not s.profile_inject_enabled:
        return ""
    try:
        conv = await repo.get_conversation(project_id, conversation_id)
        if conv is None or not conv.owner_uid:
            return ""
        prof = await repo.get_user_profile(project_id, conv.owner_uid)
        return render_profile_block(prof, s.profile_max_chars)
    except Exception:  # noqa: BLE001 - 画像注入失败绝不阻断问答
        return ""


async def retrieve_context(
    *, repo: WikiRepository, vectors: VectorStore, embedder: EmbeddingProvider,
    project_id: UUID, query: str, exact_query: str | None = None,
    limit: int = _MAX_CONTEXT_PAGES,
) -> tuple[str, list[dict]]:
    """检索相关页 → 拼上下文 + 引用列表。**公开:供 chat / answer_once / 外部 agent 复用。**

    exact_query:用户原始问题(改写前),用于整段精准匹配加权。limit:取多少页拼上下文。
    返回 (context 文本, references 列表)。
    """
    hits = await hybrid_search(
        repo=repo, vectors=vectors, embedder=embedder,
        project_id=project_id, query=query, limit=limit,
        exact_query=exact_query,
    )
    refs: list[dict] = []
    parts: list[str] = []
    for i, h in enumerate(hits, 1):
        page = await repo.get_page(project_id, h.slug)
        if page is None:
            continue
        refs.append({"slug": h.slug, "title": h.title, "type": h.type, "score": h.score})
        parts.append(f"### [{i}] {page.title}({page.type})\n{page.body}")
    return "\n\n".join(parts), refs


async def answer_once(
    *,
    repo: WikiRepository,
    vectors: VectorStore,
    embedder: EmbeddingProvider,
    llm_config: LLMConfig,
    project_id: UUID,
    query: str,
    llm_complete: LlmComplete = default_complete,
) -> tuple[str, list[dict]]:
    """一次性(非流式)回答一个问题,**不落库任何消息**。供评估调用。

    走与 chat_stream 相同的检索 + system prompt,确保评估的就是线上同款问答链路。
    返回 (answer, refs)。
    """
    # 可选:按后端 env 决定是否先改写查询(只用于检索;回答仍针对用户原问)
    search_q, _ = await rewrite_query(
        llm_complete=llm_complete, llm_config=llm_config,
        repo=repo, vectors=vectors, embedder=embedder, project_id=project_id, query=query,
    )
    context, refs = await retrieve_context(
        repo=repo, vectors=vectors, embedder=embedder, project_id=project_id,
        query=search_q, exact_query=query,
    )
    messages = [
        ChatMessage(role=Role.system, content=await _system_prompt(repo, project_id, context)),
        ChatMessage(role=Role.user, content=query),
    ]
    answer = await llm_complete(llm_config, messages)
    return answer, refs


async def chat_stream(
    *,
    repo: WikiRepository,
    vectors: VectorStore,
    embedder: EmbeddingProvider,
    llm_config: LLMConfig,
    project_id: UUID,
    conversation_id: UUID,
    query: str,
    llm_stream: LlmStream = default_stream,
    llm_complete: LlmComplete = default_complete,  # 仅用于可选的查询改写
) -> AsyncIterator[dict]:
    # 1) 存用户消息
    timer = StepTimer()
    await timer.timed("save_user", repo.add_message(
        Message(conversation_id=conversation_id, role="user", content=query)
    ))

    # 2) 检索:可选先按后端 env 改写查询(只用于检索;问答仍针对用户原问)
    search_q, _ = await timer.timed("rewrite", rewrite_query(
        llm_complete=llm_complete, llm_config=llm_config,
        repo=repo, vectors=vectors, embedder=embedder, project_id=project_id, query=query,
    ))
    hits = await timer.timed("search", hybrid_search(
        repo=repo, vectors=vectors, embedder=embedder,
        project_id=project_id, query=search_q, limit=_MAX_CONTEXT_PAGES,
        exact_query=query,   # 用户原始问题(改写前)做整段精准匹配
    ))
    refs: list[dict] = []
    parts: list[str] = []
    for i, h in enumerate(hits, 1):
        page = await repo.get_page(project_id, h.slug)
        if page is None:
            continue
        refs.append({"slug": h.slug, "title": h.title, "type": h.type, "score": h.score})
        parts.append(f"### [{i}] {page.title}({page.type})\n{page.body}")
    context = "\n\n".join(parts)

    # 先把引用发给前端(便于即时展示来源)
    yield {"type": "references", "items": refs}

    # 3) 组装消息:system(上下文 + 可选用户画像)+ 历史 + 当前问题
    history = await timer.timed("history", repo.list_messages(conversation_id))
    user_profile = await _profile_text(repo, project_id, conversation_id)
    messages = [ChatMessage(
        role=Role.system,
        content=await _system_prompt(repo, project_id, context, user_profile),
    )]
    for m in history[-_MAX_HISTORY:]:
        if m.role in ("user", "assistant"):
            messages.append(ChatMessage(role=Role(m.role), content=m.content))
    # 当前问题已作为最后一条 user message 存入 history,这里不重复添加

    # 4) 流式调 LLM(记首 token 延迟 ttft 与总生成 llm)
    answer = ""
    _llm0 = perf_counter()
    _ttft = False
    label = f"chat project={project_id} conv={conversation_id}"
    try:
        async for token in llm_stream(llm_config, messages):
            if not _ttft:
                timer.mark("ttft", (perf_counter() - _llm0) * 1000)
                _ttft = True
            answer += token
            yield {"type": "token", "text": token}
        timer.mark("llm", (perf_counter() - _llm0) * 1000)
    except Exception as e:  # noqa: BLE001
        timer.mark("llm", (perf_counter() - _llm0) * 1000)
        timer.log(label, error=1)
        yield {"type": "error", "message": str(e)}
        return

    # 5) 存助手消息(含引用)
    saved = await timer.timed("persist", repo.add_message(
        Message(conversation_id=conversation_id, role="assistant", content=answer, references=refs)
    ))
    timer.log(label, refs=len(refs), ans_len=len(answer))
    yield {"type": "done", "message_id": str(saved.id)}
