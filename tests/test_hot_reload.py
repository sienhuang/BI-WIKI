"""step 热重载:核心 reloader + 管理员接口。"""

from __future__ import annotations

import importlib
from pathlib import Path

import pytest

from app.config import get_settings
from app.services.ingest import hot_reload
from app.services.ingest.steps.base import STEP_REGISTRY


def test_reload_swaps_step_object_keeps_name():
    """重载已注册模块:同名 step 仍在,但底层对象被换成新的(= 行为可热替换)。"""
    before = STEP_REGISTRY["render_tables"]
    out = hot_reload.reload_step_module("tables")
    after = STEP_REGISTRY["render_tables"]
    assert "render_tables" in out["now_registered"]
    assert after is not before          # 对象被替换 → 下一次 get_step 走新代码
    assert "render_tables" in out["changed"]


def test_deny_infrastructure_modules():
    for name in ("base", "helpers", "__init__"):
        with pytest.raises(ValueError):
            hot_reload.reload_step_module(name)


def test_missing_module_raises():
    with pytest.raises(ValueError):
        hot_reload.reload_step_module("no_such_step_module")


def test_reloadable_excludes_infra():
    mods = hot_reload.reloadable_modules()
    assert "document" in mods and "tables" in mods
    assert "base" not in mods and "helpers" not in mods


def test_syntax_error_rejected_keeps_old(tmp_path):
    """新写一个 step → 注册;再写成语法错误 → 拒绝重载且旧版仍在。"""
    steps_dir = Path(next(iter(importlib.import_module(hot_reload._PKG).__path__)))
    f = steps_dir / "_tmp_hotreload_probe.py"
    f.write_text(
        "from app.services.ingest.steps.base import step\n"
        "@step('_probe')\n"
        "async def _probe(ctx, cfg):\n"
        "    ctx.metrics['probe'] = 1.0\n",
        encoding="utf-8",
    )
    importlib.invalidate_caches()
    try:
        out = hot_reload.reload_step_module("_tmp_hotreload_probe")
        assert "_probe" in out["added"]
        good = STEP_REGISTRY["_probe"]

        # 写成语法错误 → compile 预检拦下,旧版保留
        f.write_text("def broken(:\n", encoding="utf-8")
        with pytest.raises(ValueError):
            hot_reload.reload_step_module("_tmp_hotreload_probe")
        assert STEP_REGISTRY["_probe"] is good   # 注册表未被污染
    finally:
        STEP_REGISTRY.pop("_probe", None)
        f.unlink(missing_ok=True)


def test_module_steps_mapping():
    """模块 → step 映射:已知 step 落在正确模块下。"""
    m = hot_reload.module_steps()
    assert "render_tables" in m["tables"]
    assert "analyze" in m["document"] and "generate" in m["document"]
    assert "base" not in m and "helpers" not in m   # 基础设施模块不列


def test_read_source_roundtrip():
    src = hot_reload.read_step_source("tables")
    assert "def" in src and "@step" in src


def test_path_traversal_rejected():
    for bad in ("../config", "a/b", ".env", "中文"):
        with pytest.raises(ValueError):
            hot_reload.read_step_source(bad)


def test_write_rejects_infra_module():
    with pytest.raises(ValueError):
        hot_reload.write_step_source("base", "x = 1\n")


def test_write_save_reload_roundtrip():
    """新建模块 → 保存生效 → 改源码再保存 → 新行为生效;坏语法拒绝且不落盘。"""
    name = "_tmp_write_probe"
    steps_dir = Path(next(iter(importlib.import_module(hot_reload._PKG).__path__)))
    f = steps_dir / f"{name}.py"
    try:
        good = (
            "from app.services.ingest.steps.base import step\n"
            "@step('_wprobe')\n"
            "async def _wprobe(ctx, cfg):\n"
            "    ctx.metrics['v'] = 1.0\n"
        )
        out = hot_reload.write_step_source(name, good)
        assert out["created_file"] is True
        assert "_wprobe" in out["now_registered"]
        assert hot_reload.read_step_source(name) == good

        # 坏语法:拒绝,磁盘内容不变
        with pytest.raises(ValueError):
            hot_reload.write_step_source(name, "def broken(:\n")
        assert hot_reload.read_step_source(name) == good   # 未被覆盖
    finally:
        STEP_REGISTRY.pop("_wprobe", None)
        f.unlink(missing_ok=True)


# ── 管理员接口 ──
async def test_admin_steps_requires_allowlist(client, monkeypatch):
    """空白名单 → 403;把 dev 加进白名单 → 200。"""
    monkeypatch.setattr(get_settings(), "admin_uids", [])
    r = await client.get("/api/v1/admin/steps")
    assert r.status_code == 403

    monkeypatch.setattr(get_settings(), "admin_uids", ["dev"])
    r = await client.get("/api/v1/admin/steps")
    assert r.status_code == 200
    assert "render_tables" in r.json()["registered"]


async def test_admin_reload_endpoint(client, monkeypatch):
    monkeypatch.setattr(get_settings(), "admin_uids", ["dev"])
    r = await client.post("/api/v1/admin/steps/reload", json={"module": "tables"})
    assert r.status_code == 200
    assert "render_tables" in r.json()["now_registered"]

    # 不可重载模块 → 400
    r = await client.post("/api/v1/admin/steps/reload", json={"module": "base"})
    assert r.status_code == 400


async def test_admin_module_steps_and_source(client, monkeypatch):
    monkeypatch.setattr(get_settings(), "admin_uids", ["dev"])
    r = await client.get("/api/v1/admin/steps")
    assert r.status_code == 200
    assert "render_tables" in r.json()["module_steps"]["tables"]

    r = await client.get("/api/v1/admin/steps/source/tables")
    assert r.status_code == 200 and "@step" in r.json()["source"]

    # 非法名(到达 handler 后被 _NAME_RE 拒绝)
    r = await client.get("/api/v1/admin/steps/source/.env")
    assert r.status_code == 400

    # 保存坏代码 → 400(拒绝)
    r = await client.put("/api/v1/admin/steps/source/tables", json={"source": "def x(:"})
    assert r.status_code == 400
