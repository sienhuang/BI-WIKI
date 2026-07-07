"""Step 热加载 —— 运行时改 step 代码,免整体重启服务。

为什么安全(不伤在途请求):编排器 `pipeline.py` 每跑一步都重新 `get_step(name)`
从全局 `STEP_REGISTRY` 现查。重载一个 step 模块 = 重跑它的 `@step(...)` 装饰器 →
用包着**新函数**的新 `_FnStep` 覆盖注册表条目。

  - 正在执行的那一步:引用的是旧 `_FnStep`,Python 引用计数保证旧函数跑完不被回收 → 用旧代码 drain。
  - 下一步 / 新 job:再 `get_step` 读到新条目 → 走新代码。
  - `register_step` 是一句 dict 赋值(GIL 下原子),无半成品可读。

安全约束:
  - **只重载 step 实现模块**;禁止 `base`(重载会新建一个 STEP_REGISTRY 打散全局)、
    `helpers`(被各 step 直接 import,重载会让它们的引用变陈旧)、`__init__`。
  - 重载前先 `compile()` 预检语法 —— 一个 typo 不该污染线上注册表。
"""

from __future__ import annotations

import asyncio
import importlib
import logging
import pkgutil
import re
from pathlib import Path

from app.services.ingest.steps.base import STEP_REGISTRY

log = logging.getLogger("biwiki.ingest.hot_reload")

_PKG = "app.services.ingest.steps"
# 不可重载/不可写:基础设施模块(重载会破坏注册表/共享函数引用)。
_DENY = {"base", "helpers", "__init__"}
# 模块短名必须是合法 python 标识符 —— 同时挡掉路径穿越(..、/ 等)。
_NAME_RE = re.compile(r"^[a-z_][a-z0-9_]*$")


def _steps_dir() -> Path:
    mod = importlib.import_module(_PKG)
    return Path(next(iter(mod.__path__)))


def _module_file(short_name: str, *, writable: bool = False) -> Path:
    """校验短名(防穿越)→ 返回模块文件路径。writable=True 时禁止基础设施模块。"""
    if not _NAME_RE.match(short_name):
        raise ValueError(f"非法模块名:{short_name!r}(须为合法标识符)")
    if writable and short_name in _DENY:
        raise ValueError(f"模块 {short_name!r} 不可编辑(基础设施模块:{sorted(_DENY)})")
    return _steps_dir() / f"{short_name}.py"


def module_steps() -> dict[str, list[str]]:
    """模块短名 → 该模块里已注册的 step 名列表。空模块也列出(值为空列表)。"""
    out: dict[str, list[str]] = {m: [] for m in reloadable_modules()}
    for name, s in STEP_REGISTRY.items():
        fn = getattr(s, "_fn", None)
        mod = getattr(fn, "__module__", "") or ""
        if mod.startswith(_PKG + "."):
            short = mod.rsplit(".", 1)[-1]
            out.setdefault(short, []).append(name)
    return {m: sorted(v) for m, v in sorted(out.items())}


def read_step_source(short_name: str) -> str:
    """读模块源码(供界面编辑)。基础设施模块可读(只读参考),写入时才禁止。"""
    path = _module_file(short_name)
    if not path.exists():
        raise ValueError(f"step 模块不存在:{path}")
    return path.read_text(encoding="utf-8")


def write_step_source(short_name: str, source: str) -> dict:
    """保存模块源码并热重载生效。语法错误则**拒绝写入**(不污染磁盘与注册表)。

    支持新建模块(short_name 对应文件不存在时创建)。新建后还需在某 recipe 引用其 step 才会被跑。
    """
    path = _module_file(short_name, writable=True)
    is_new = not path.exists()
    try:
        compile(source, str(path), "exec")   # 写盘前预检 —— 坏代码不落地
    except SyntaxError as e:
        raise ValueError(f"语法错误,已拒绝保存:{e}") from e
    path.write_text(source, encoding="utf-8")
    importlib.invalidate_caches()            # 新文件需让 import 机制感知
    result = reload_step_module(short_name)
    result["created_file"] = is_new
    log.warning("hot-reload 保存源码:%s(new=%s)→ %s", short_name, is_new, result)
    return result


def reloadable_modules() -> list[str]:
    """steps 包下可热重载的模块短名(排除基础设施模块)。"""
    out = []
    for info in pkgutil.iter_modules([str(_steps_dir())]):
        if info.name not in _DENY and not info.ispkg:
            out.append(info.name)
    return sorted(out)


def reload_step_module(short_name: str) -> dict:
    """重载 steps 包下某个模块,触发 @step 重新注册。短名如 'document'/'tables'。

    返回 {module, added, changed, now_registered}。语法错误/不可重载会抛 ValueError。
    """
    if short_name in _DENY:
        raise ValueError(f"模块 {short_name!r} 不可热重载(基础设施模块:{sorted(_DENY)})")
    path = _module_file(short_name)
    if not path.exists():
        raise ValueError(f"step 模块不存在:{path}")

    # 预检语法:typo 不该污染已生效的注册表。
    src = path.read_text(encoding="utf-8")
    try:
        compile(src, str(path), "exec")
    except SyntaxError as e:
        raise ValueError(f"{short_name}.py 语法错误,已拒绝重载:{e}") from e

    before = dict(STEP_REGISTRY)
    fqmn = f"{_PKG}.{short_name}"
    mod = importlib.import_module(fqmn)   # 首次导入(全新文件)即触发注册
    importlib.reload(mod)                 # 已加载的则重跑顶层 → @step 覆盖
    after = set(STEP_REGISTRY)

    added = sorted(after - set(before))
    # 名字已存在但对象被换掉的 = 真正"改了行为"的 step
    changed = sorted(n for n in after & set(before) if STEP_REGISTRY[n] is not before[n])
    log.warning("hot-reload 模块 %s:added=%s changed=%s", short_name, added, changed)
    return {"module": short_name, "added": added, "changed": changed,
            "now_registered": sorted(after)}


def reload_all_steps() -> list[dict]:
    """重载全部可重载 step 模块。"""
    return [reload_step_module(name) for name in reloadable_modules()]


class StepFileWatcher:
    """零依赖的文件监视器:轮询 steps/*.py 的 mtime,变了就热重载该模块。

    用 asyncio 任务而非线程,贴合现有进程内并发模型;不引入 watchdog 依赖。
    """

    def __init__(self, interval_s: float = 2.0) -> None:
        self.interval_s = interval_s
        self._task: asyncio.Task | None = None
        self._mtimes: dict[str, float] = {}

    def _snapshot(self) -> dict[str, float]:
        d = _steps_dir()
        out = {}
        for name in reloadable_modules():
            p = d / f"{name}.py"
            try:
                out[name] = p.stat().st_mtime
            except OSError:
                continue
        return out

    async def start(self) -> None:
        self._mtimes = self._snapshot()   # 基线:启动时不触发重载
        self._task = asyncio.create_task(self._loop(), name="step-file-watcher")
        log.info("step 文件监视已启动(每 %.1fs 轮询,%d 个模块)", self.interval_s, len(self._mtimes))

    async def _loop(self) -> None:
        while True:
            await asyncio.sleep(self.interval_s)
            try:
                cur = self._snapshot()
                for name, mt in cur.items():
                    if self._mtimes.get(name) != mt:
                        try:
                            reload_step_module(name)
                        except ValueError as e:   # 语法错误等:记日志,保留旧版,等下次保存
                            log.warning("自动重载 %s 失败,保留旧版:%s", name, e)
                        finally:
                            self._mtimes[name] = mt   # 无论成败都更新基线,避免反复重试坏文件
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001 - 监视器自身不应崩
                log.warning("step 文件监视轮询出错:%s", e)

    async def stop(self) -> None:
        if self._task is not None:
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                pass
            self._task = None
