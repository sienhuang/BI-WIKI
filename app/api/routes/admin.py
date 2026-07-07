"""运维接口(/admin/*)—— 仅管理员(settings.admin_uids 白名单)可用。

step 热重载:运行时改 step 代码后,免整体重启即生效。在途请求 drain 到旧逻辑,
新请求/下一步走新代码(原理见 app/services/ingest/hot_reload.py)。
能在运行进程里执行新代码 = 任意代码执行面,故严格收口 + 审计日志。
"""

from __future__ import annotations

import logging

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.api.deps import require_admin
from app.config import get_settings
from app.services.auth.base import Principal
from app.services.ingest import hot_reload

log = logging.getLogger("biwiki.admin")

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])


class ReloadRequest(BaseModel):
    module: str   # steps 包下模块短名(如 'document'/'tables'),或 'all' 重载全部


class SourceRequest(BaseModel):
    source: str   # 模块完整源码


@router.get("/steps")
async def list_steps() -> dict:
    """列出已注册 step、可热重载模块,以及每个模块包含哪些 step。"""
    return {
        "registered": sorted(hot_reload.STEP_REGISTRY),
        "reloadable_modules": hot_reload.reloadable_modules(),
        "module_steps": hot_reload.module_steps(),
        "hot_reload_enabled": get_settings().hot_reload_enabled,
        "watch_enabled": get_settings().hot_reload_watch,
    }


@router.get("/steps/source/{module}")
async def get_step_source(module: str) -> dict:
    """读某个 step 模块的源码(供界面编辑)。"""
    try:
        return {"module": module, "source": hot_reload.read_step_source(module)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e


@router.put("/steps/source/{module}")
async def put_step_source(
    module: str,
    body: SourceRequest,
    principal: Principal = Depends(require_admin),
) -> dict:
    """保存 step 模块源码并热重载生效。语法错误则拒绝保存(不落盘、不动注册表)。"""
    if not get_settings().hot_reload_enabled:
        raise HTTPException(status_code=403, detail="热重载接口已禁用(hot_reload_enabled=False)")
    try:
        result = hot_reload.write_step_source(module, body.source)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
    log.warning("ADMIN edit-step by uid=%s module=%s → %s", principal.uid, module, result)
    return result


@router.post("/steps/reload")
async def reload_steps(
    body: ReloadRequest,
    principal: Principal = Depends(require_admin),
) -> dict:
    """热重载一个(或全部)step 模块。"""
    # TODO(多 worker 部署,方案待定): HTTP 重载只作用于命中的那个进程;
    #   要全量生效需逐个触发,或开启服务端文件自动重载(HOT_RELOAD_WATCH)。
    #   后续考虑统一方案(如广播重载信号 / 共享版本号),暂未定。
    if not get_settings().hot_reload_enabled:
        raise HTTPException(status_code=403, detail="热重载接口已禁用(hot_reload_enabled=False)")
    try:
        if body.module == "all":
            result = {"reloaded": hot_reload.reload_all_steps()}
        else:
            result = hot_reload.reload_step_module(body.module)
    except ValueError as e:   # 语法错误 / 不可重载 / 模块不存在
        raise HTTPException(status_code=400, detail=str(e)) from e
    # 审计:谁、重载了什么、结果
    log.warning("ADMIN hot-reload by uid=%s module=%s → %s", principal.uid, body.module, result)
    return result
