"""存储工厂选型 + S3ObjectStore(注入假 boto3 client,不连真实 S3)。"""

from __future__ import annotations

from app.config import Settings
from app.infra.storage.factory import get_object_store
from app.infra.storage.local import LocalObjectStore
from app.infra.storage.s3 import S3ObjectStore


def test_factory_local():
    store = get_object_store(Settings(storage_backend="local", storage_root="/tmp/x"))
    assert isinstance(store, LocalObjectStore)


def test_factory_s3():
    store = get_object_store(Settings(storage_backend="s3", s3_bucket="b"))
    assert isinstance(store, S3ObjectStore)


class _Body:
    def __init__(self, data: bytes):
        self._data = data

    def read(self) -> bytes:
        return self._data


class FakeS3Client:
    """最小化的 boto3 s3 client 替身。"""

    def __init__(self):
        self.store: dict[str, bytes] = {}

    def put_object(self, *, Bucket, Key, Body):
        self.store[Key] = Body

    def get_object(self, *, Bucket, Key):
        return {"Body": _Body(self.store[Key])}

    def head_object(self, *, Bucket, Key):
        from botocore.exceptions import ClientError

        if Key not in self.store:
            raise ClientError({"Error": {"Code": "404"}}, "HeadObject")
        return {}


async def test_s3_put_get_exists():
    store = S3ObjectStore("bucket", client=FakeS3Client())
    assert await store.exists("k") is False
    await store.put("k", b"hello s3")
    assert await store.exists("k") is True
    assert await store.get("k") == b"hello s3"
