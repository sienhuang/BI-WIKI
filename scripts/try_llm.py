"""手动验证真实 LLM 端点 / CLI。

用法(在项目根、激活 venv 后):
    python scripts/try_llm.py "用一句话介绍你自己"

读取 .env 里的 LLM_* 配置:
  - OpenAI 兼容端点:LLM_PROVIDER=openai + LLM_BASE_URL + LLM_API_KEY + LLM_MODEL
  - 本地 CLI:        LLM_PROVIDER=cli + LLM_CLI_COMMAND（如 ["claude","-p"]）
"""

import asyncio
import sys

from app.services.llm.client import config_from_settings, stream_chat
from app.services.llm.types import ChatMessage, Role


async def main() -> None:
    prompt = sys.argv[1] if len(sys.argv) > 1 else "你好,用一句话介绍你自己。捏可以做什么东西"
    cfg = config_from_settings()
    # print(f"[provider={cfg.provider.value} model={cfg.model} base_url={cfg.base_url}]\n")

    messages = [
        ChatMessage(role=Role.system, content="你是一个简洁的助手。"),
        ChatMessage(role=Role.user, content=prompt),
    ]
    async for token in stream_chat(cfg, messages):
        print(token, end="", flush=True)
    print()


if __name__ == "__main__":
    asyncio.run(main())
