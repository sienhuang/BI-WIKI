"""日志基础设施(参考 mock-manus 的 infra/logger)。

用法:
  - 启动时调用一次 setup_logging() 配置根 logger(见 app/main.py)。
  - 各模块顶部:`logger = logging.getLogger(__name__)`,然后 logger.info/warning/error。
    不要再用 print(),以便统一格式、级别控制与重定向。
"""

from .logging import setup_logging

__all__ = ["setup_logging"]
