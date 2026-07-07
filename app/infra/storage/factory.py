"""按配置选对象存储实现:local → LocalObjectStore;s3 → S3ObjectStore。"""

from __future__ import annotations

from app.config import Settings
from app.infra.storage.base import ObjectStore
from app.infra.storage.local import LocalObjectStore
from app.infra.storage.s3 import S3ObjectStore


def get_object_store(
    settings: Settings, backend: str | None = None, local_root: str | None = None
) -> ObjectStore:
    """按 backend 建存储;backend 为空时用 settings.storage_backend(主存储)。

    local_root 仅 local 后端用:指定根目录(扫描外部文件夹时传扫描目录);空=storage_root。
    """
    chosen = backend or settings.storage_backend
    if chosen == "s3":
        return S3ObjectStore(
            settings.s3_bucket,
            endpoint_url=settings.s3_endpoint_url,
            region=settings.s3_region,
            access_key=settings.s3_access_key,
            secret_key=settings.s3_secret_key,
        )
    return LocalObjectStore(local_root or settings.storage_root)
