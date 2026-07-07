"""本地开发认证:忽略 token,永远返回一个固定用户。

用于本地/单机,无需 MOA 网络,不破坏现有无登录的使用方式。
"""

from __future__ import annotations

from app.services.auth.base import Principal


class DevAuthProvider:
    def __init__(self, uid: str = "dev", name: str = "本地开发者"):
        self._uid = uid
        self._name = name

    async def authenticate(self, token: str | None, hints: dict | None = None) -> Principal:
        return Principal(uid=self._uid, name=self._name, nick=self._uid)
