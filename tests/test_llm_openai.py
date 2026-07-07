"""OpenAI 兼容 provider 测试:用 httpx MockTransport 伪造 SSE 流,不烧真 token。"""

from __future__ import annotations

import httpx

from app.services.llm.openai_compat import OpenAICompatibleProvider
from app.services.llm.types import ChatMessage, LLMConfig, Role


def _sse_body() -> bytes:
    # 模拟服务端 SSE:三段增量 + [DONE]
    lines = [
        'data: {"choices":[{"delta":{"content":"Hello"}}]}',
        'data: {"choices":[{"delta":{"content":" "}}]}',
        'data: {"choices":[{"delta":{"content":"world"}}]}',
        "data: [DONE]",
    ]
    return ("\n\n".join(lines) + "\n\n").encode()


async def test_openai_stream_parses_tokens():
    captured: dict = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["url"] = str(request.url)
        captured["body"] = request.content
        return httpx.Response(200, content=_sse_body())

    mock = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    cfg = LLMConfig(model="test-model", base_url="http://fake/v1", api_key="k")
    provider = OpenAICompatibleProvider(cfg, http_client=mock)

    tokens = [t async for t in provider.stream_chat([ChatMessage(role=Role.user, content="hi")])]
    await mock.aclose()

    assert "".join(tokens) == "Hello world"
    assert captured["url"].endswith("/v1/chat/completions")
    assert b'"stream":true' in captured["body"]  # httpx 紧凑 JSON,无空格
