"""LLM 统一入口:根据 LLMConfig 选 provider,提供 stream_chat / complete。

业务层(ingest、chat)只调这里,不直接 new 具体 provider。
"""

from __future__ import annotations

from typing import AsyncIterator

from app.config import get_settings
from app.services.llm.base import LLMProvider
from app.services.llm.cli import CliProvider
from app.services.llm.openai_compat import OpenAICompatibleProvider
from app.services.llm.types import ChatMessage, LLMConfig, ProviderType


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
    provider = get_provider(config)
    async for token in provider.stream_chat(
        messages, temperature=temperature, max_tokens=max_tokens
    ):
        yield token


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
