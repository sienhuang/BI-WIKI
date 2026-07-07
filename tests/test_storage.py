"""LocalObjectStore 测试:put/get/exists 往返 + 路径穿越防护。"""

from __future__ import annotations

import pytest

from app.infra.storage.local import LocalObjectStore


async def test_put_get_roundtrip(tmp_path):
    store = LocalObjectStore(str(tmp_path / "s"))
    key = "proj/abc/file.bin"
    assert await store.exists(key) is False
    await store.put(key, b"hello bytes")
    assert await store.exists(key) is True
    assert await store.get(key) == b"hello bytes"


async def test_path_traversal_blocked(tmp_path):
    store = LocalObjectStore(str(tmp_path / "s"))
    with pytest.raises(ValueError, match="越界"):
        await store.put("../escape.txt", b"x")
