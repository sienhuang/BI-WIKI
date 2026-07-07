"""自动 ingest 的文件过滤判定。

移植自 llm_wiki 的 isPathAllowedBySourceWatch(src/lib/source-watch-config.ts):
扩展名白/黑名单 + glob 排除 + 跳过隐藏文件 + 大小上限。
服务端把「文件变更事件」换成「HTTP 上传」,其余判定一致。
"""

from __future__ import annotations

from fnmatch import fnmatch

from app.config import get_settings


def _ext(filename: str) -> str:
    return filename.rsplit(".", 1)[-1].lower() if "." in filename else ""


def is_ingestable_upload(filename: str, size_bytes: int) -> bool:
    s = get_settings()
    name = filename.strip()
    if not name or name.startswith("."):
        return False
    # glob 排除(临时/草稿/锁文件等)
    for pat in s.auto_ingest_exclude_globs:
        if fnmatch(name, pat):
            return False
    ext = _ext(name)
    if ext and ext in s.auto_ingest_exclude_exts:
        return False
    inc = s.auto_ingest_include_exts
    if inc and (not ext or ext not in inc):
        return False
    if size_bytes > s.auto_ingest_max_file_size_mb * 1024 * 1024:
        return False
    return True
