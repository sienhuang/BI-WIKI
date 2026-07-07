"""认证抽象。

Principal = 当前请求的身份(来自 moa uid 或 dev 固定用户)。
AuthProvider.authenticate(token) -> Principal,失败抛 AuthError。
业务层只认 Principal,不关心是 dev 还是 moa。
"""

from __future__ import annotations

from typing import Protocol

from pydantic import BaseModel


class Principal(BaseModel):
    uid: str            # 稳定用户标识(moa uid 或 dev 固定值)
    name: str = ""
    nick: str = ""


class AuthError(Exception):
    pass


class AuthProvider(Protocol):
    async def authenticate(self, token: str | None, hints: dict | None = None) -> Principal:
        """hints:来自请求头的身份线索(moa 的 uid/nick/name),token 校验后用于确定身份。"""
        ...
