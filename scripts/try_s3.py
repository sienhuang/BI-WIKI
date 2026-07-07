"""验证真实 S3/MinIO 连通:建桶 + put/get/exists。

用法(项目根、激活 venv 后):
    python scripts/try_s3.py

读取 .env 的 STORAGE_BACKEND=s3 + S3_*。本地 MinIO 填 S3_ENDPOINT_URL=http://localhost:9000。
"""

import asyncio
import logging

from app.config import get_settings
from app.infra.logger import setup_logging
from app.infra.storage.s3 import S3ObjectStore

logger = logging.getLogger(__name__)


async def main() -> None:
    s = get_settings()
    logger.info("endpoint=%s bucket=%s", s.s3_endpoint_url or "(AWS)", s.s3_bucket)
    store = S3ObjectStore(
        s.s3_bucket,
        endpoint_url=s.s3_endpoint_url,
        region=s.s3_region,
        access_key=s.s3_access_key,
        secret_key=s.s3_secret_key,
    )
    await store.ensure_bucket()
    logger.info("桶就绪 ✅")

    key = "temp/2026-06-04/hello.txt"
    await store.put(key, "你好 S3 / MinIO".encode())
    logger.info("写入 ✅")
    logger.info("exists: %s", await store.exists(key))
    logger.info("读回: %s", (await store.get(key)).decode())


if __name__ == "__main__":
    setup_logging()
    asyncio.run(main())
