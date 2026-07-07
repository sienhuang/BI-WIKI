"""LLM 相关的数据类型。"""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class Role(str, Enum):
    system = "system"
    user = "user"
    assistant = "assistant"


class ChatMessage(BaseModel):
    role: Role
    content: str


class ProviderType(str, Enum):
    openai = "openai"   # OpenAI 兼容 HTTP 端点
    cli = "cli"         # 本地 CLI 子进程(claude/codex/...)


class LLMConfig(BaseModel):
    """一次 LLM 调用所需的全部配置。可来自项目设置 / 请求 / 全局默认。"""

    provider: ProviderType = ProviderType.openai
    model: str = "gpt-4o-mini"
    temperature: float = 0.1
    max_tokens: int | None = None
    timeout_s: float = 600.0

    # OpenAI 兼容端点
    base_url: str = "https://api.openai.com/v1"
    api_key: str = ""

    # CLI 模式:启动命令(prompt 经 stdin 传入)。例:["claude", "-p"]
    cli_command: list[str] = Field(default_factory=list)
