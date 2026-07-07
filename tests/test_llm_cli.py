"""CLI provider 测试:用一个真实 python 子进程当「CLI」,验证 stdin→stdout 流式管道。

不依赖 claude/codex 是否安装——用 sys.executable 跑一段读 stdin、写 stdout 的脚本。
"""

from __future__ import annotations

import sys

import pytest

from app.services.llm.client import complete
from app.services.llm.types import ChatMessage, LLMConfig, ProviderType, Role


async def test_cli_streams_stdout_from_stdin():
    # 这个「CLI」读取 stdin 全部内容,前面加 GOT: 再原样吐回 stdout
    script = "import sys; d = sys.stdin.read(); sys.stdout.write('GOT:' + d)"
    cfg = LLMConfig(provider=ProviderType.cli, cli_command=[sys.executable, "-c", script])

    out = await complete(cfg, [ChatMessage(role=Role.user, content="hello-cli")])

    print(out)
    assert out.startswith("GOT:")
    assert "hello-cli" in out  # prompt 经 stdin 正确传入


async def test_cli_nonzero_exit_raises():
    script = "import sys; sys.stderr.write('boom'); sys.exit(3)"
    cfg = LLMConfig(provider=ProviderType.cli, cli_command=[sys.executable, "-c", script])

    with pytest.raises(RuntimeError, match="退出码 3"):
        await complete(cfg, [ChatMessage(role=Role.user, content="x")])


async def test_cli_requires_command():
    cfg = LLMConfig(provider=ProviderType.cli, cli_command=[])
    with pytest.raises(ValueError, match="cli_command"):
        await complete(cfg, [ChatMessage(role=Role.user, content="x")])
