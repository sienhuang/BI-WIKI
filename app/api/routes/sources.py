"""原始来源(上传文档)REST 路由。

  POST /api/v1/projects/{pid}/sources             上传文件(multipart)
  GET  /api/v1/projects/{pid}/sources             列出来源
  GET  /api/v1/projects/{pid}/sources/{sid}/text  预览抽取的文本(验证预处理)

上传流程:读字节 → SHA256 → 按 hash 查重(已存在则直接复用)→ 存对象存储 → 建 Source。
对象 key 约定:"<project_id>/<hash>/<safe_filename>"。
"""

from __future__ import annotations

import hashlib
import os
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, UploadFile

from app.api.deps import (
    get_job_runner,
    get_principal,
    get_repo,
    get_store,
    verify_project_access,
)
from app.services.auth.base import Principal
from app.services.quota import check_can_upload
from app.domain.models import Job, Source
from app.domain.repository import WikiRepository
from app.infra.storage.base import ObjectStore
from app.services.ingest.runner import IngestJobRunner
from app.services.preprocess import UnsupportedFileType, extract_text

router = APIRouter(
    prefix="/projects/{project_id}/sources",
    tags=["sources"],
    dependencies=[Depends(verify_project_access)],
)


async def _require_project(project_id: UUID, repo: WikiRepository) -> None:
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")


@router.post("", response_model=Source, status_code=201)
async def upload_source(
    project_id: UUID,
    file: UploadFile,
    repo: WikiRepository = Depends(get_repo),
    store: ObjectStore = Depends(get_store),
    principal: Principal = Depends(get_principal),
    runner: IngestJobRunner = Depends(get_job_runner),
) -> Source:
    await _require_project(project_id, repo)

    data = await file.read()
    content_hash = hashlib.sha256(data).hexdigest()

    # 查重:同一文件已上传过 → 直接复用,不重复存储(也不重复计配额)
    existing = await repo.get_source_by_hash(project_id, content_hash)
    if existing is not None:
        return existing

    # 存储配额(超限抛 QuotaError → 403)
    await check_can_upload(repo, principal.uid, len(data))

    # 自动 ingest:项目开启(或全局默认)且文件通过过滤 → 直接排队
    from app.config import get_settings
    from app.services.source_watch import is_ingestable_upload


    safe_name = os.path.basename(file.filename or "upload.bin")
    key = f"{get_settings().storage_root}/{project_id}/{content_hash}/{safe_name}"
    await store.put(key, data)

    source = Source(
        project_id=project_id,
        filename=safe_name,
        object_key=key,
        hash=content_hash,
        size_bytes=len(data),
    )
    created = await repo.create_source(source)

    project = await repo.get_project(project_id)
    effective = (
        project.auto_ingest
        if project and project.auto_ingest is not None
        else get_settings().auto_ingest_default
    )
    if effective and is_ingestable_upload(safe_name, len(data)):
        await runner.schedule(project_id, created.id)

    return created


@router.get("", response_model=list[Source])
async def list_sources(
    project_id: UUID,
    limit: int = 100,
    offset: int = 0,
    filename: str | None = None,  # 传入则按文件名子串(不区分大小写)过滤
    repo: WikiRepository = Depends(get_repo),
) -> list[Source]:
    return await repo.list_sources(
        project_id, limit=limit, offset=offset, filename=filename
    )


@router.get("/{source_id}/text")
async def source_text(
    project_id: UUID,
    source_id: UUID,
    repo: WikiRepository = Depends(get_repo),
    store: ObjectStore = Depends(get_store),
) -> dict:
    source = await repo.get_source(project_id, source_id)
    if source is None:
        raise HTTPException(status_code=404, detail="source not found")
    data = await store.get(source.object_key)
    try:
        text = extract_text(source.filename, data)
    except UnsupportedFileType as e:
        raise HTTPException(status_code=415, detail=str(e)) from e
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
    return {"source_id": str(source_id), "filename": source.filename, "text": text}


@router.post("/{source_id}/ingest", response_model=Job, status_code=202)
async def ingest(
    project_id: UUID,
    source_id: UUID,
    repo: WikiRepository = Depends(get_repo),
    runner: IngestJobRunner = Depends(get_job_runner),
) -> Job:
    """异步触发 ingest:立即返回 Job(pending),后台执行。轮询 GET /jobs/{id} 看进度。"""
    await _require_project(project_id, repo)
    if await repo.get_source(project_id, source_id) is None:
        raise HTTPException(status_code=404, detail="source not found")
    return await runner.schedule(project_id, source_id)
