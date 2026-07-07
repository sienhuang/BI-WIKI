"""便捷启动入口。

两种启动方式皆可:
  1) 命令行:  uvicorn app.main:app --reload --port 8000
  2) 直接运行本文件(PyCharm 绿色运行按钮):python main.py

生产环境用 gunicorn + uvicorn worker,不走这里。
"""

import uvicorn

from app.config import get_settings


def main() -> None:
    settings = get_settings()
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,  # debug 时改代码自动重启
    )


if __name__ == "__main__":
    main()
