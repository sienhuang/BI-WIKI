"""认证 + 多租户隔离测试。"""

from __future__ import annotations

import httpx
import pytest

from app.services.auth.base import AuthError
from app.services.auth.dev import DevAuthProvider
from app.services.auth.moa import MoaAuthProvider


# ── provider 单测 ──
async def test_dev_provider_returns_fixed_user():
    p = await DevAuthProvider("u1", "张三").authenticate(None)
    assert p.uid == "u1" and p.name == "张三"


async def test_moa_provider_valid_token():
    def handler(req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"code": 0, "result": {"token": "t", "project": 651}})

    mock = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    # token 有效 + 前端带来的身份 hints(nick 作唯一识别 ID)
    p = await MoaAuthProvider("http://moa", 651, http_client=mock).authenticate(
        "tok", {"nick": "irishuang", "name": "李四", "uid": "999"}
    )
    await mock.aclose()
    assert p.uid == "irishuang" and p.nick == "irishuang"


async def test_moa_provider_bad_code_raises():
    def handler(req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"code": -1})

    mock = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    with pytest.raises(AuthError):
        await MoaAuthProvider("http://moa", 0, http_client=mock).authenticate("tok")
    await mock.aclose()


async def test_moa_provider_missing_token_raises():
    with pytest.raises(AuthError, match="X-MOA-Token"):
        await MoaAuthProvider("http://moa", 0).authenticate(None)


# ── 多租户隔离(API 级)──
async def test_project_isolation_between_users(app, client):
    from app.services.auth.dev import DevAuthProvider

    # 用户 A 建项目
    app.state.auth_provider = DevAuthProvider("userA")
    a = await client.post("/api/v1/projects", json={"name": "A的库"})
    pidA = a.json()["id"]
    assert (await client.get("/api/v1/projects")).json()[0]["name"] == "A的库"

    # 切换到用户 B:看不到 A 的项目,访问 A 的项目被拒
    app.state.auth_provider = DevAuthProvider("userB")
    assert (await client.get("/api/v1/projects")).json() == []
    forbidden = await client.get(f"/api/v1/projects/{pidA}")
    assert forbidden.status_code == 403
    # B 访问 A 项目下的页面也被拦
    pages = await client.get(f"/api/v1/projects/{pidA}/pages")
    assert pages.status_code == 403


async def test_owner_can_access_own_project(app, client):
    from app.services.auth.dev import DevAuthProvider

    app.state.auth_provider = DevAuthProvider("owner1")
    p = await client.post("/api/v1/projects", json={"name": "我的"})
    pid = p.json()["id"]
    assert (await client.get(f"/api/v1/projects/{pid}")).status_code == 200
    assert (await client.get(f"/api/v1/projects/{pid}/pages")).status_code == 200
