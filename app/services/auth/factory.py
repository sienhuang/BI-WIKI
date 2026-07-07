"""按配置构造 AuthProvider。"""

from __future__ import annotations

from app.config import Settings
from app.services.auth.base import AuthProvider
from app.services.auth.dev import DevAuthProvider
from app.services.auth.moa import MoaAuthProvider


def get_auth_provider(settings: Settings) -> AuthProvider:
    if settings.auth_mode == "moa":
        return MoaAuthProvider(settings.moa_base_url, settings.moa_project_id)
    return DevAuthProvider(settings.dev_user_uid, settings.dev_user_name)
