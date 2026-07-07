"""本地 CLI provider —— 等价于原项目的 claude-cli / codex-cli transport。

把消息拼成一段 prompt 经 stdin 喂给子进程,流式读取 stdout 作为输出。
对任何「读 stdin、流式写 stdout 文本」的 CLI 通用;具体命令由 cli_command 配置,
例如 ["claude", "-p"] 或 ["codex", "exec"]。

注意(M3 简化):stderr 在进程结束后统一读取。对话型 CLI 通常输出量可控,
若遇到 stderr 海量输出导致缓冲阻塞,后续里程碑再改成并发 drain。
"""

from __future__ import annotations

import asyncio
from typing import AsyncIterator

from app.services.llm.types import ChatMessage, LLMConfig, Role


def messages_to_prompt(messages: list[ChatMessage]) -> str:
    """把多条消息拍平成一段纯文本 prompt。

    system 作为开头指令,其余按角色标注。多数本地 CLI 只吃一段文本,这样最通用。
    """
    parts: list[str] = []
    for m in messages:
        if m.role == Role.system:
            parts.append(m.content)
        else:
            parts.append(f"[{m.role.value}]\n{m.content}")
    return "\n\n".join(parts)


class CliProvider:
    def __init__(self, config: LLMConfig):
        self._c = config

    async def stream_chat(
        self,
        messages: list[ChatMessage],
        *,
        temperature: float | None = None,   # CLI 模式忽略(由 CLI 自身/参数决定)
        max_tokens: int | None = None,
    ) -> AsyncIterator[str]:
        if not self._c.cli_command:
            raise ValueError("CLI 模式需要配置 cli_command,例如 ['claude', '-p']")

        prompt = messages_to_prompt(messages)

        proc = await asyncio.create_subprocess_exec(
            *self._c.cli_command,
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        # 写入 prompt 后关闭 stdin,告诉 CLI 输入结束
        assert proc.stdin is not None and proc.stdout is not None
        proc.stdin.write(prompt.encode("utf-8"))
        await proc.stdin.drain()
        proc.stdin.close()

        # 流式读 stdout
        while True:
            chunk = await proc.stdout.read(1024)
            if not chunk:
                break
            yield chunk.decode("utf-8", errors="replace")

        await proc.wait()
        if proc.returncode != 0:
            err = b""
            if proc.stderr is not None:
                err = await proc.stderr.read()
            raise RuntimeError(
                f"CLI 进程退出码 {proc.returncode}: {err.decode('utf-8', errors='replace')}"
            )
