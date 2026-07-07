"""定时扫描「扫描源存储」前缀,自动导入新文件(原项目 Scheduled Import 的服务端版)。

扫描源(scan_store)与主存储(main_store)解耦:主存储可以是 local,扫描源可以是 S3。
逻辑:周期性 list scan_store 的 scan_prefix 下对象 → 文件过滤(扩展名/大小)→
按 scan_key 去重(已导入跳过,不重复下载)→ 新对象从 scan_store 下载、复制进 main_store →
建 Source(object_key 指向 main_store,scan_key 记原始 key)→ 触发 ingest。
"""

from __future__ import annotations

import asyncio
import hashlib
import logging
import os
import time

from app.domain.models import Source
from app.domain.repository import WikiRepository
from app.infra.storage.base import ObjectStore
from app.services.ingest.runner import IngestJobRunner
from app.services.source_watch import is_ingestable_upload

logger = logging.getLogger(__name__)


async def scan_project(
    *,
    project,
    scan_store: ObjectStore,
    main_store: ObjectStore,
    repo: WikiRepository,
    runner: IngestJobRunner,
) -> int:
    """扫一个项目的 scan_prefix,把新文件复制进主存储并 ingest,返回新导入数。"""
    if not project.scan_prefix:
        return 0
    # 归一化前缀:对象 key 不带 ./ 或开头 /,剥掉以免匹配不上
    prefix = project.scan_prefix.strip()
    while prefix.startswith("./"):
        prefix = prefix[2:]
    prefix = prefix.lstrip("/")
    objs = await scan_store.list_objects(prefix)
    imported = 0
    for o in objs:
        # 并发闸:在途 ingest 任务已达上限,本轮停止加载剩余文件,留到下次扫描再继续,
        # 避免一次性压入过多任务把后端打崩。
        if not runner.has_capacity():
            logger.info(
                "scheduled-import %s: 在途 ingest 任务已达上限 %d,本轮暂停加载剩余文件",
                project.name, runner.max_concurrent,
            )
            break
        name = o.key.rsplit("/", 1)[-1]
        if not is_ingestable_upload(name, o.size):
            continue
        # 按扫描源 key 去重:已导入过的跳过(不下载)
        if await repo.get_source_by_scan_key(project.id, o.key) is not None:
            continue

        # 从扫描源下载 → 复制进主存储(ingest 从主存储读) todo 这个其实是不是可以不用进行复制到主路径下？
        data = await scan_store.get(o.key)
        content_hash = hashlib.sha256(data).hexdigest()
        main_key = f"{project.id}/{content_hash}/{os.path.basename(name)}"
        await main_store.put(main_key, data)

        src = await repo.create_source(
            Source(
                project_id=project.id,
                filename=name,
                object_key=main_key,
                hash=content_hash,
                size_bytes=len(data),
                scan_key=o.key,
            )
        )
        await runner.schedule(project.id, src.id)
        imported += 1
    return imported


class ScheduledImporter:
    """进程内定时扫描器。每 check_interval_s 醒一次,扫所有到期的项目。"""

    def __init__(
        self,
        repo: WikiRepository,
        scan_store: ObjectStore,
        main_store: ObjectStore,
        runner: IngestJobRunner,
        check_interval_s: int = 60,
    ):
        self._repo = repo
        self._scan_store = scan_store
        self._main_store = main_store
        self._runner = runner
        self._check_interval_s = check_interval_s
        self._last: dict[str, float] = {}   # project_id -> 上次扫描的单调时间
        self._task: asyncio.Task | None = None

    async def start(self) -> None:
        self._task = asyncio.create_task(self._loop())

    async def stop(self) -> None:
        if self._task is not None:
            self._task.cancel()
            self._task = None

    async def _loop(self) -> None:
        while True:
            try:
                await self.tick()
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001 - 后台任务,单次失败不该退出循环
                logger.error("scheduled-import tick 失败: %s", e)
            await asyncio.sleep(self._check_interval_s)

    async def tick(self) -> None:
        now = time.monotonic()
        for p in await self._repo.list_projects():   # 全部项目(管理员级扫描)
            if not p.scan_prefix or p.scan_interval_min <= 0:
                logger.info("scheduled-import %s: 项目未开启自动文件扫描能力", p.name)
                continue
            due = now - self._last.get(str(p.id), 0.0) >= p.scan_interval_min * 60
            if not due:
                continue
            self._last[str(p.id)] = now
            n = await scan_project(
                project=p, scan_store=self._scan_store, main_store=self._main_store,
                repo=self._repo, runner=self._runner,
            )
            if n:
                logger.info("scheduled-import %s: 自动导入 %d 个新文件", p.name, n)
