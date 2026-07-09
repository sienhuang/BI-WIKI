"""API 输入 DTO(请求体)。

响应直接复用 domain.models(Page/Project),它们本就是 Pydantic,FastAPI 能序列化。
输入单独定义,是为了把「客户端能传什么」和「领域模型内部字段(id/version/hash...)」分开——
客户端不该也不能直接设 id/version/content_hash。
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class ProjectCreate(BaseModel):
    name: str
    schema_md: str = ""
    purpose_md: str = ""
    auto_ingest: bool | None = None   # 上传后自动 ingest;None=用全局默认
    glossary_mining: bool | None = None   # 参与定时 glossary 挖掘;None/True=参与,False=排除


class ProjectUpdate(BaseModel):
    auto_ingest: bool | None = None
    glossary_mining: bool | None = None
    scan_prefix: str | None = None
    scan_interval_min: int | None = None
    name: str | None = None
    purpose_md: str | None = None       # 项目目标 / 描述
    schema_md: str | None = None


class PageUpsert(BaseModel):
    """PUT 一个页面时客户端提供的内容。slug 走 URL 路径,不在 body 里。"""

    type: str
    title: str
    body: str = ""
    frontmatter: dict = Field(default_factory=dict)
    expected_version: int | None = None   # 乐观锁:客户端编辑前看到的版本号(M10-3)
