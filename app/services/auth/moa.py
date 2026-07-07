"""Moonton MOA SSO 认证(复刻自 mtbi 前端 useUserAuth 的校验逻辑)。

前端把 MOA token 放在请求头 X-MOA-Token。这里通过 MOA 的 /api/refresh 端点校验:
  POST {moa_base_url}/api/refresh {token}
  → { code: 0, result: { token, project, ... } }   code==0 且 project 匹配即有效。

注意(本地无法测):
  - refresh 端点不一定回传 uid;真实环境拿用户唯一标识应改用 MOA RPC checkToken
    (见参考项目 bi_api_common 的 AuthService.checkToken,返回 iUid/sName)。
  - 本地连不上 login.moa.moonton.net,所以此 provider 在本地仅作结构占位 + mock 测试,
    部署到 Moonton 内网后才真正生效(把 auth_mode 设为 "moa")。
"""

from __future__ import annotations

import httpx

from app.services.auth.base import AuthError, Principal


class MoaAuthProvider:
    def __init__(self, base_url: str, project_id: int, *, http_client: httpx.AsyncClient | None = None):
        self._base = base_url.rstrip("/")
        self._project = project_id
        self._http = http_client

    async def authenticate(self, token: str | None, hints: dict | None = None) -> Principal:
        if not token:
            raise AuthError("缺少 X-MOA-Token")
        hints = hints or {}

        owns = self._http is None
        client = self._http or httpx.AsyncClient(timeout=10)
        try:
            resp = await client.post(f"{self._base}/api/refresh", json={"token": token})
            resp.raise_for_status()
            data = resp.json()
        except Exception as e:  # noqa: BLE001
            raise AuthError(f"MOA 校验失败: {e}") from e
        finally:
            if owns:
                await client.aclose()

        if data.get("code") != 0:
            raise AuthError(f"MOA token 无效: code={data.get('code')}")
        result = data.get("result") or {}
        if self._project and str(result.get("project")) != str(self._project):
            raise AuthError("MOA 项目不匹配")

        # 身份(归属标识):用 nick(MOA 的用户唯一识别 ID)。
        # 注意:token 已校验有效,身份用前端 hints 是务实做法;生产应改用 MOA RPC checkToken
        # 在服务端把 token 与 nick 绑定,避免持有有效 token 者伪冒他人身份。
        nick = hints.get("nick") or str(result.get("nick") or "")
        name = hints.get("name") or str(result.get("name") or "")
        uid = nick or name or hints.get("uid") or str(result.get("uid") or token[:24])
        return Principal(uid=uid, name=name, nick=nick)
