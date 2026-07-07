"""LLMProvider 抽象接口。

所有 provider(OpenAI 兼容 / CLI / 未来的 Anthropic 原生等)都实现这个协议:
给定消息列表,异步流式 yield 文本增量(token deltas)。
上层 stream_chat 只认这个接口,不关心底下是 HTTP 还是子进程。
"""

from __future__ import annotations

from typing import AsyncIterator, Protocol

from app.services.llm.types import ChatMessage


class LLMProvider(Protocol):
    def stream_chat(
        self,
        messages: list[ChatMessage],
        *,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> AsyncIterator[str]:
        """异步生成器:逐段 yield 模型输出的文本增量。"""
        ...
