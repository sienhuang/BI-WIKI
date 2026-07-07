"""本地文件系统实现的 ObjectStore。

key 映射为 root 下的相对路径。用 asyncio.to_thread 把同步文件 IO 挪出事件循环,
避免阻塞。做了路径穿越防护(key 解析后必须仍在 root 内)。
"""

from __future__ import annotations

import asyncio
import os

from app.infra.storage.base import ObjectInfo


class LocalObjectStore:
    def __init__(self, root: str):
        self._root = os.path.abspath(root)
        os.makedirs(self._root, exist_ok=True)

    def _resolve(self, key: str) -> str:
        # 规整并防穿越:最终路径必须仍在 root 之内
        path = os.path.abspath(os.path.join(self._root, key))
        if not path.startswith(self._root + os.sep) and path != self._root:
            raise ValueError(f"非法 key(越界):{key}")
        return path

    async def put(self, key: str, data: bytes) -> str:
        def _write() -> None:
            path = self._resolve(key)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)

        await asyncio.to_thread(_write)
        return key

    async def get(self, key: str) -> bytes:
        def _read() -> bytes:
            with open(self._resolve(key), "rb") as f:
                return f.read()

        return await asyncio.to_thread(_read)

    async def exists(self, key: str) -> bool:
        return await asyncio.to_thread(lambda: os.path.exists(self._resolve(key)))

    async def list_objects(self, prefix: str) -> list[ObjectInfo]:
        def _list() -> list[ObjectInfo]:
            out: list[ObjectInfo] = []
            # 若前缀对应一个真实子目录,只 walk 它(避免扫整个 root,如 node_modules/.venv)
            base = os.path.join(self._root, prefix.rstrip("/"))
            walk_root = base if os.path.isdir(base) else self._root
            for dirpath, _, files in os.walk(walk_root):
                for fn in files:
                    full = os.path.join(dirpath, fn)
                    key = os.path.relpath(full, self._root).replace(os.sep, "/")
                    if key.startswith(prefix):
                        out.append(ObjectInfo(key=key, size=os.path.getsize(full)))
            return out

        return await asyncio.to_thread(_list)
