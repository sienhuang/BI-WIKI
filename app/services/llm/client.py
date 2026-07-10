"""LLM 统一入口:根据 LLMConfig 选 provider,提供 stream_chat / complete。

业务层(ingest、chat)只调这里,不直接 new 具体 provider。
"""

from __future__ import annotations

from typing import AsyncIterator

from opentelemetry import trace

from app.config import get_settings
from app.services.llm.base import LLMProvider
from app.services.llm.cli import CliProvider
from app.services.llm.openai_compat import OpenAICompatibleProvider
from app.services.llm.types import ChatMessage, LLMConfig, ProviderType

# 可观测:LLM 调用埋点。otel 未初始化时是 no-op tracer(非记录 span,零开销)。
_tracer = trace.get_tracer("biwiki.llm")


def get_provider(config: LLMConfig) -> LLMProvider:
    if config.provider == ProviderType.openai:
        return OpenAICompatibleProvider(config)
    if config.provider == ProviderType.cli:
        return CliProvider(config)
    raise ValueError(f"未知 provider: {config.provider}")


def config_from_settings() -> LLMConfig:
    """从全局配置(.env)构造默认 LLMConfig。"""
    s = get_settings()
    return LLMConfig(
        provider=ProviderType(s.llm_provider),
        model=s.llm_model,
        base_url=s.llm_base_url,
        api_key=s.llm_api_key,
        max_tokens=s.llm_max_tokens,
        cli_command=s.llm_cli_command,
    )


async def stream_chat(
    config: LLMConfig,
    messages: list[ChatMessage],
    *,
    temperature: float | None = None,
    max_tokens: int | None = None,
) -> AsyncIterator[str]:
    # GenAI 语义约定 span:所有 LLM 调用(chat/eval/refine/glossary/profile)都过这里。
    # 用 start_span+finally 而非 start_as_current_span——避开异步生成器跨 yield 的上下文串位坑。
    span = _tracer.start_span("llm.generate")
    span.set_attribute("gen_ai.system", config.provider.value)
    span.set_attribute("gen_ai.request.model", config.model or "")
    if max_tokens or config.max_tokens:
        span.set_attribute("gen_ai.request.max_tokens", int(max_tokens or config.max_tokens))
    span.set_attribute("gen_ai.prompt.message_count", len(messages))
    if get_settings().otel_capture_content and messages:
        # 合规开关:默认关。开了也只记最后一条用户消息的前 200 字预览,不记全文。
        span.set_attribute("gen_ai.prompt.preview", (messages[-1].content or "")[:200])
    chunks = 0
    try:
        provider = get_provider(config)
        async for token in provider.stream_chat(
            messages, temperature=temperature, max_tokens=max_tokens
        ):
            chunks += 1
            yield token
    except Exception as e:
        span.record_exception(e)
        span.set_status(trace.Status(trace.StatusCode.ERROR))
        raise
    finally:
        span.set_attribute("gen_ai.response.chunk_count", chunks)  # 无原生 token 数时按 chunk 近似
        span.end()


async def complete(
    config: LLMConfig,
    messages: list[ChatMessage],
    *,
    temperature: float | None = None,
    max_tokens: int | None = None,
) -> str:
    """非流式便捷封装:把流拼成完整字符串。"""
    chunks = [
        tok
        async for tok in stream_chat(
            config, messages, temperature=temperature, max_tokens=max_tokens
        )
    ]
    return "".join(chunks)
