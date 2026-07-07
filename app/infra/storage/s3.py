"""S3 / MinIO 对象存储实现(参考 mock-manus 的 boto3 + threadpool 模式)。

mock-manus 用同步 boto3,并用 run_in_threadpool 把阻塞调用包成异步,本实现沿用。
对外满足 ObjectStore 接口:async put(key, bytes)/get(key)->bytes/exists(key)->bool。
endpoint_url 留空走 AWS;填 http://localhost:9000 即可对接本地 MinIO。
"""

from __future__ import annotations

from starlette.concurrency import run_in_threadpool

from app.infra.storage.base import ObjectInfo


class S3ObjectStore:
    def __init__(
        self,
        bucket: str,
        *,
        endpoint_url: str | None = None,
        region: str | None = None,
        access_key: str | None = None,
        secret_key: str | None = None,
        client=None,  # 注入用于测试;为空则用 boto3 现建(构建客户端不发网络请求)
    ):
        self._bucket = bucket
        if client is not None:
            self._client = client
        else:
            import boto3

            session = boto3.session.Session(
                region_name=region or None,
                aws_access_key_id=access_key or None,
                aws_secret_access_key=secret_key or None,
            )
            self._client = session.client("s3", endpoint_url=endpoint_url or None)

    async def ensure_bucket(self) -> None:
        """桶不存在则创建(MinIO/本地开发友好)。启动时调用一次。"""
        def _ensure() -> None:
            from botocore.exceptions import ClientError

            try:
                self._client.head_bucket(Bucket=self._bucket)
            except ClientError:
                self._client.create_bucket(Bucket=self._bucket)

        await run_in_threadpool(_ensure)

    async def put(self, key: str, data: bytes) -> str:
        await run_in_threadpool(
            self._client.put_object, Bucket=self._bucket, Key=key, Body=data
        )
        return key

    async def get(self, key: str) -> bytes:
        def _get() -> bytes:
            resp = self._client.get_object(Bucket=self._bucket, Key=key)
            return resp["Body"].read()

        return await run_in_threadpool(_get)

    async def exists(self, key: str) -> bool:
        def _head() -> bool:
            from botocore.exceptions import ClientError

            try:
                self._client.head_object(Bucket=self._bucket, Key=key)
                return True
            except ClientError as e:
                code = str(e.response.get("Error", {}).get("Code", ""))
                if code in ("404", "NoSuchKey", "NotFound"):
                    return False
                raise

        return await run_in_threadpool(_head)

    async def list_objects(self, prefix: str) -> list[ObjectInfo]:
        def _list() -> list[ObjectInfo]:
            out: list[ObjectInfo] = []
            paginator = self._client.get_paginator("list_objects_v2")
            for page in paginator.paginate(Bucket=self._bucket, Prefix=prefix):
                for obj in page.get("Contents", []):
                    key = obj["Key"]
                    if key.endswith("/"):   # 跳过「目录占位」对象
                        continue
                    out.append(
                        ObjectInfo(
                            key=key,
                            size=int(obj.get("Size", 0)),
                            etag=str(obj.get("ETag", "")).strip('"'),
                        )
                    )
            return out

        return await run_in_threadpool(_list)
