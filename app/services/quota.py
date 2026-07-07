"""配额(M10-4):按用户(owner_uid)计量与限额。

用量大部分从 DB 实时算(项目数/页数/存储),LLM 字符数从计数器读。
超限抛 QuotaError → 路由映射成 403。
"""

from __future__ import annotations

from pydantic import BaseModel

from app.config import get_settings
from app.domain.repository import WikiRepository


class QuotaError(Exception):
    def __init__(self, resource: str, used: int, limit: int):
        super().__init__(f"配额超限:{resource} {used}/{limit}")
        self.resource = resource
        self.used = used
        self.limit = limit


class Limits(BaseModel):
    max_projects: int
    max_pages: int
    max_storage_bytes: int
    max_llm_chars: int


class Usage(BaseModel):
    projects: int
    pages: int
    storage_bytes: int
    llm_chars: int
    limits: Limits


def current_limits() -> Limits:
    s = get_settings()
    return Limits(
        max_projects=s.quota_max_projects,
        max_pages=s.quota_max_pages,
        max_storage_bytes=s.quota_max_storage_mb * 1024 * 1024,
        max_llm_chars=s.quota_max_llm_chars,
    )


async def compute_usage(repo: WikiRepository, owner_uid: str) -> Usage:
    return Usage(
        projects=await repo.count_projects(owner_uid),
        pages=await repo.count_pages(owner_uid),
        storage_bytes=await repo.sum_source_bytes(owner_uid),
        llm_chars=await repo.get_llm_chars(owner_uid),
        limits=current_limits(),
    )


async def check_can_create_project(repo: WikiRepository, owner_uid: str) -> None:
    lim = current_limits()
    used = await repo.count_projects(owner_uid)
    if used >= lim.max_projects:
        raise QuotaError("项目数", used, lim.max_projects)


async def check_can_upload(repo: WikiRepository, owner_uid: str, incoming_bytes: int) -> None:
    lim = current_limits()
    used = await repo.sum_source_bytes(owner_uid)
    if used + incoming_bytes > lim.max_storage_bytes:
        raise QuotaError("存储字节", used + incoming_bytes, lim.max_storage_bytes)


async def check_can_add_page(repo: WikiRepository, owner_uid: str) -> None:
    lim = current_limits()
    used = await repo.count_pages(owner_uid)
    if used >= lim.max_pages:
        raise QuotaError("页面数", used, lim.max_pages)
