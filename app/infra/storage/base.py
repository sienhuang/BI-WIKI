"""ObjectStore 抽象:存/取二进制对象。

业务层用 key(如 "<project>/<hash>/<filename>")存取原始文档,
不关心底下是本地磁盘还是 S3/MinIO。换实现不动上层。
"""

from __future__ import annotations

from typing import Protocol

from pydantic import BaseModel


class ObjectInfo(BaseModel):
    key: str
    size: int = 0
    etag: str = ""   # 内容指纹(S3 的 ETag;local 留空)


class ObjectStore(Protocol):
    async def put(self, key: str, data: bytes) -> str:
        """写入并返回最终 key。"""
        ...

    async def get(self, key: str) -> bytes:
        ...

    async def exists(self, key: str) -> bool:
        ...

    async def list_objects(self, prefix: str) -> list[ObjectInfo]:
        """列出某前缀下的对象(定时扫描自动导入用)。"""
        ...
