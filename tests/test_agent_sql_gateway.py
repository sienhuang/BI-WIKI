"""M1 执行网关护栏单测:用 fake executor,不碰真实数仓。

覆盖五道护栏:总开关关拒绝 / 写操作拒绝(不调 executor)/ 未知表拒绝 / 成功+LIMIT注入 /
超行数截断 / 超时。执行开关通过 monkeypatch 打开(默认关)。
"""

from __future__ import annotations

import asyncio

from app.config import get_settings
from app.services.agent import sql_gateway
from app.services.agent.sql_gateway import (
    MtbiCliError,
    SqlExecutorResult,
    _extract_query_id,
    _parse_mtbi_json,
    execute_sql,
    mtbi_cli_executor,
)

ALLOWED = {"ml_ods.login"}


def _enable_exec(monkeypatch):
    """打开执行总开关(默认关)。get_settings 有缓存,直接改单例属性。"""
    s = get_settings()
    monkeypatch.setattr(s, "agent_execute_enabled", True, raising=False)


def _fake_executor(columns, rows, *, record=None):
    async def ex(sql, engine, timeout_s):
        if record is not None:
            record["sql"] = sql
            record["engine"] = engine
        return columns, rows
    return ex


async def test_refuses_when_disabled(monkeypatch):
    # 开关关时:即便是完美只读 SQL 也拒绝,且不调 executor。显式关掉,不依赖 .env 默认
    monkeypatch.setattr(get_settings(), "agent_execute_enabled", False, raising=False)
    called = {"n": 0}

    async def ex(sql, engine, timeout_s):
        called["n"] += 1
        return [], []

    res = await execute_sql(
        sql="SELECT dt FROM ml_ods.login LIMIT 10", allowed_tables=ALLOWED, executor=ex,
    )
    assert res.ok is False and "未开启" in res.error and called["n"] == 0


async def test_write_sql_rejected_without_executing(monkeypatch):
    _enable_exec(monkeypatch)
    called = {"n": 0}

    async def ex(sql, engine, timeout_s):
        called["n"] += 1
        return [], []

    res = await execute_sql(
        sql="DELETE FROM ml_ods.login", allowed_tables=ALLOWED, executor=ex,
    )
    assert res.ok is False and "拒绝执行" in res.error and called["n"] == 0


async def test_unknown_table_rejected(monkeypatch):
    _enable_exec(monkeypatch)
    res = await execute_sql(
        sql="SELECT * FROM ml_ods.ghost LIMIT 5", allowed_tables=ALLOWED,
        executor=_fake_executor([], []),
    )
    assert res.ok is False and "拒绝执行" in res.error


async def test_success_injects_limit_when_missing(monkeypatch):
    _enable_exec(monkeypatch)
    rec = {}
    res = await execute_sql(
        sql="SELECT dt, uid FROM ml_ods.login",   # 无 LIMIT
        allowed_tables=ALLOWED, executor=_fake_executor(["dt", "uid"], [["d1", 1], ["d2", 2]], record=rec),
        row_limit=100,
    )
    assert res.ok is True and res.row_count == 2 and res.columns == ["dt", "uid"]
    assert res.executed_sql.rstrip().endswith("LIMIT 100")   # 强制注入
    assert "LIMIT 100" in rec["sql"]


async def test_existing_limit_not_double_injected(monkeypatch):
    _enable_exec(monkeypatch)
    rec = {}
    res = await execute_sql(
        sql="SELECT dt FROM ml_ods.login LIMIT 5",
        allowed_tables=ALLOWED, executor=_fake_executor(["dt"], [["d"]], record=rec),
        row_limit=100,
    )
    assert res.ok is True and rec["sql"].count("LIMIT") == 1


async def test_rows_truncated_to_row_limit(monkeypatch):
    _enable_exec(monkeypatch)
    rows = [[i] for i in range(10)]
    res = await execute_sql(
        sql="SELECT uid FROM ml_ods.login LIMIT 3",   # 引擎没守规矩多返了
        allowed_tables=ALLOWED, executor=_fake_executor(["uid"], rows), row_limit=3,
    )
    assert res.ok is True and res.row_count == 3 and res.truncated is True


async def test_timeout_returns_error(monkeypatch):
    _enable_exec(monkeypatch)
    monkeypatch.setattr(sql_gateway, "_TIMEOUT_GRACE_S", 0.05)  # backstop≈0.05s,免真等

    async def slow(sql, engine, timeout_s):
        await asyncio.sleep(10)
        return [], []

    res = await execute_sql(
        sql="SELECT dt FROM ml_ods.login LIMIT 1", allowed_tables=ALLOWED,
        executor=slow, timeout_s=0,   # backstop≈0.05s → 立刻超时
    )
    assert res.ok is False and "超时" in res.error


async def test_executor_exception_wrapped(monkeypatch):
    _enable_exec(monkeypatch)

    async def boom(sql, engine, timeout_s):
        raise RuntimeError("presto 连接失败")

    res = await execute_sql(
        sql="SELECT dt FROM ml_ods.login LIMIT 1", allowed_tables=ALLOWED, executor=boom,
    )
    assert res.ok is False and "执行失败" in res.error and "presto" in res.error


def test_parse_real_mtbi_json_shape():
    columns, rows = _parse_mtbi_json('[{"day":"2026-07-14","dau":"42"},{"day":"2026-07-15","dau":"43"}]')
    assert columns == ["day", "dau"]
    assert rows == [["2026-07-14", "42"], ["2026-07-15", "43"]]
    assert _extract_query_id("queryId: abc123\n") == "abc123"


def test_parse_mtbi_json_rejects_old_guessed_shape():
    try:
        _parse_mtbi_json('{"columns":["x"],"rows":[[1]]}')
    except MtbiCliError as e:
        assert "不是数组" in str(e)
    else:
        raise AssertionError("旧的猜测协议不应被当成成功结果")


async def test_real_executor_protocol_and_timeout_flags(monkeypatch):
    called = {}

    class FakeProcess:
        returncode = 0

        async def communicate(self):
            return b'[{"biwiki_probe":"1"}]', b"queryId: q123\n"

    async def fake_subprocess_exec(*args, **kwargs):
        called["args"] = args
        called["kwargs"] = kwargs
        return FakeProcess()

    monkeypatch.setattr(asyncio, "create_subprocess_exec", fake_subprocess_exec)
    result = await mtbi_cli_executor("SELECT 1", "PRESTO", 30)
    assert result == SqlExecutorResult(
        columns=["biwiki_probe"], rows=[["1"]], query_id="q123"
    )
    assert "--format" in called["args"] and "json" in called["args"]
    assert "--no-progress" in called["args"]
    assert called["args"][-4:] == ("--timeout", "30s", "--remote-timeout", "30s")


async def test_real_executor_preserves_query_id_on_error(monkeypatch):
    class FakeProcess:
        returncode = 1

        async def communicate(self):
            return b"", b"queryId: failed123\n\xe9\x94\x99\xe8\xaf\xaf\xef\xbc\x9aSYNTAX_ERROR\n"

    async def fake_subprocess_exec(*args, **kwargs):
        return FakeProcess()

    monkeypatch.setattr(asyncio, "create_subprocess_exec", fake_subprocess_exec)
    try:
        await mtbi_cli_executor("SELECT FROM", "PRESTO", 30)
    except MtbiCliError as e:
        assert e.query_id == "failed123" and "SYNTAX_ERROR" in str(e)
        assert "queryId" not in str(e)
    else:
        raise AssertionError("mtbi-cli 非零退出必须抛错")


async def test_execute_sql_keeps_executor_query_id(monkeypatch):
    _enable_exec(monkeypatch)

    async def ex(sql, engine, timeout_s):
        return SqlExecutorResult(columns=["dt"], rows=[["d1"]], query_id="audit123")

    res = await execute_sql(
        sql="SELECT dt FROM ml_ods.login LIMIT 1", allowed_tables=ALLOWED, executor=ex,
    )
    assert res.ok is True and res.query_id == "audit123"
    assert res.as_dict()["query_id"] == "audit123"
