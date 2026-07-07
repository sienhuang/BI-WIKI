"""根 logger 配置(参考 mock-manus 的 infra/logger/logging.py,并扩展文件输出)。

setup_logging() 幂等地重置根 logger:清掉已有 handler(避免与 uvicorn 的
dictConfig 冲突/重复),按 settings.log_level 设级别,挂控制台 handler(stderr);
若 settings.log_to_file 为真,再挂一个带大小轮转的文件 handler。

控制台与文件用同一套格式与级别。stderr 在 Python 中无缓冲,容器里更可靠。
"""

from __future__ import annotations

import logging
import sys
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path

from app.config import get_settings

# 项目根:本文件在 app/infra/logger/logging.py,上溯三级即仓库根。相对日志路径据此解析。
_PROJECT_ROOT = Path(__file__).resolve().parents[3]


def _resolve_log_path(log_file: str) -> Path:
    p = Path(log_file)
    return p if p.is_absolute() else _PROJECT_ROOT / p


def setup_logging() -> None:
    settings = get_settings()

    root_logger = logging.getLogger()

    # 清除已有 handler,避免重复初始化(如 uvicorn 重配置)导致日志重复输出
    root_logger.handlers.clear()

    # 解析级别字符串;非法值兜底为 INFO
    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    root_logger.setLevel(level)

    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # 1) 控制台 handler(始终开启)
    console_handler = logging.StreamHandler(sys.stderr)
    console_handler.setFormatter(formatter)
    console_handler.setLevel(level)
    root_logger.addHandler(console_handler)

    # 2) 文件 handler(可选,按时间轮转)
    file_path: Path | None = None
    if settings.log_to_file:
        file_path = _resolve_log_path(settings.log_file)
        file_path.parent.mkdir(parents=True, exist_ok=True)  # 确保日志目录存在
        file_handler = TimedRotatingFileHandler(
            file_path,
            when=settings.log_rotate_when,   # midnight / H / D / W0-W6 …
            backupCount=settings.log_backup_count,
            encoding="utf-8",
        )
        # 轮转后历史文件名追加日期后缀,如 biwiki.log.2026-06-11
        file_handler.suffix = "%Y-%m-%d"
        file_handler.setFormatter(formatter)
        file_handler.setLevel(level)
        root_logger.addHandler(file_handler)

    root_logger.info(
        "日志系统初始化完成 (level=%s, file=%s)",
        settings.log_level.upper(),
        file_path if file_path else "off",
    )
