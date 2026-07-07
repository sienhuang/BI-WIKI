"""OpenAI 兼容端点 provider。

适配任何走 OpenAI /chat/completions 协议的服务:OpenAI 本体、Azure、
Ollama(/v1)、vLLM、LM Studio、公司内网端点等——只要改 base_url + model 即可。

流式:stream=True 时服务端返回 SSE,每行 `data: {json}`,增量在
choices[0].delta.content;以 `data: [DONE]` 结束。
"""

from __future__ import annotations

import json
from typing import AsyncIterator

import httpx

from app.services.llm.types import ChatMessage, LLMConfig


class OpenAICompatibleProvider:
    def __init__(self, config: LLMConfig, *, http_client: httpx.AsyncClient | None = None):
        self._c = config
        # 允许注入 client(测试用 MockTransport);否则每次调用临时建一个。
        self._http = http_client

    async def stream_chat(
        self,
        messages: list[ChatMessage],
        *,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> AsyncIterator[str]:
        payload: dict = {
            "model": self._c.model,
            "messages": [{"role": m.role.value, "content": m.content} for m in messages],
            "stream": True,
            "temperature": self._c.temperature if temperature is None else temperature,
        }
        mt = max_tokens if max_tokens is not None else self._c.max_tokens
        if mt is not None:
            payload["max_tokens"] = mt

        headers = {}
        if self._c.api_key:
            headers["Authorization"] = f"Bearer {self._c.api_key}"

        url = self._c.base_url.rstrip("/") + "/chat/completions"

        owns_client = self._http is None
        client = self._http or httpx.AsyncClient(timeout=self._c.timeout_s)
        try:
            async with client.stream("POST", url, json=payload, headers=headers) as resp:
                resp.raise_for_status()
                async for line in resp.aiter_lines():
                    if not line or not line.startswith("data:"):
                        continue
                    data = line[len("data:"):].strip()
                    if data == "[DONE]":
                        break
                    try:
                        obj = json.loads(data)
                    except json.JSONDecodeError:
                        continue
                    choices = obj.get("choices") or [{}]
                    delta = (choices[0].get("delta") or {}).get("content")
                    if delta:
                        yield delta
        finally:
            if owns_client:
                await client.aclose()
