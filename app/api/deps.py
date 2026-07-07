"""FastAPI 依赖注入。

路由通过 Depends(get_repo) 拿到 WikiRepository,而不关心它具体是
SqlWikiRepository 还是别的实现——这层依赖倒置让接口层与存储实现解耦。
repo 在 app 启动时(lifespan)挂到 app.state.repo。
"""

from __future__ import annotations

from uuid import UUID

from fastapi import Depends, Header, HTTPException, Request

from app.domain.repository import WikiRepository
from app.infra.storage.base import ObjectStore
from app.services.auth.base import AuthError, Principal
from app.services.llm.client import complete as _default_complete


def get_repo(request: Request) -> WikiRepository:
    return request.app.state.repo


def get_store(request: Request) -> ObjectStore:
    return request.app.state.store


def get_llm_complete(request: Request):
    """LLM 调用入口。默认走真实 client.complete;测试可在 app.state 注入 mock。"""
    return getattr(request.app.state, "llm_complete", None) or _default_complete


def get_job_runner(request: Request):
    """ingest 异步任务执行器,启动时挂到 app.state.job_runner。"""
    return request.app.state.job_runner


def get_refine_runner(request: Request):
    """知识库二次提炼异步执行器,启动时挂到 app.state.refine_runner。"""
    return request.app.state.refine_runner


def get_embedder(request: Request):
    return request.app.state.embedder


def get_vectors(request: Request):
    return request.app.state.vectors


def get_llm_stream(request: Request):
    """LLM 流式入口。默认 client.stream_chat;测试可在 app.state 注入 fake。"""
    from app.services.llm.client import stream_chat as _default_stream

    return getattr(request.app.state, "llm_stream", None) or _default_stream


def get_eval_store(request: Request):
    """评估存储,启动时挂到 app.state.eval_store。"""
    return request.app.state.eval_store


def get_eval_runner(request: Request):
    """评估异步执行器,启动时挂到 app.state.eval_runner。"""
    return request.app.state.eval_runner


# ── 认证（M10）──
async def get_principal(
    request: Request,
    x_moa_token: str | None = Header(default=None, alias="X-MOA-Token"),
    x_moa_uid: str | None = Header(default=None, alias="X-MOA-Uid"),
    x_moa_nick: str | None = Header(default=None, alias="X-MOA-Nick"),
    x_moa_name: str | None = Header(default=None, alias="X-MOA-Name"),
) -> Principal:
    """当前请求身份。dev 模式忽略 token 返回固定用户;moa 模式校验 X-MOA-Token。"""
    from urllib.parse import unquote

    provider = request.app.state.auth_provider
    # 前端对 nick/name 做了 URL 编码(可能含中文),这里解码
    hints = {
        "uid": unquote(x_moa_uid) if x_moa_uid else None,
        "nick": unquote(x_moa_nick) if x_moa_nick else None,
        "name": unquote(x_moa_name) if x_moa_name else None,
    }
    try:
        return await provider.authenticate(x_moa_token, hints)
    except AuthError as e:
        raise HTTPException(status_code=401, detail=str(e)) from e


async def require_admin(principal: Principal = Depends(get_principal)) -> Principal:
    """管理员门:uid 必须在 settings.admin_uids 白名单内(空白名单 = 禁止所有人)。

    用于 /admin/* 等运维接口(如 step 热重载),这些接口能在运行进程里执行新代码,必须严格收口。
    """
    from app.config import get_settings

    admins = get_settings().admin_uids
    if not admins or principal.uid not in admins:
        raise HTTPException(status_code=403, detail="需要管理员权限")
    return principal


async def verify_project_access(
    project_id: UUID,
    principal: Principal = Depends(get_principal),
    repo: WikiRepository = Depends(get_repo),
):
    """项目级访问门:项目必须存在,且属于当前用户(或历史无主项目)。

    作为「/projects/{project_id}/…」各路由的 router 级依赖,统一拦截越权访问。
    """
    project = await repo.get_project(project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="project not found")
    if project.owner_uid is not None and project.owner_uid != principal.uid:
        raise HTTPException(status_code=403, detail="无权访问该项目")
    return project
