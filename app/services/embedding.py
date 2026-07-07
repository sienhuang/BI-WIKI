"""Embedding 服务:把文本批量转成向量。

两种 provider(同一接口,切换只改配置):
  - LocalEmbeddingProvider :SentenceTransformer 进程内加载本地/HF 模型,无需远程端点。
  - RemoteEmbeddingProvider:调 OpenAI 兼容 /embeddings 端点。
embed_texts / EmbeddingConfig 是 remote 的底层调用,保留供复用与测试。
"""

from __future__ import annotations

import asyncio
from typing import Protocol

import httpx
from pydantic import BaseModel


class EmbeddingConfig(BaseModel):
    base_url: str = "https://api.openai.com/v1"
    api_key: str = ""
    model: str = "text-embedding-3-small"
    timeout_s: float = 60.0


class EmbeddingProvider(Protocol):
    @property
    def dim(self) -> int:
        """向量维度(建 Milvus collection 用)。"""
        ...

    async def embed(self, texts: list[str]) -> list[list[float]]:
        ...


async def embed_texts(
    texts: list[str],
    config: EmbeddingConfig,
    *,
    http_client: httpx.AsyncClient | None = None,
) -> list[list[float]]:
    if not texts:
        return []

    payload = {"model": config.model, "input": texts}
    headers = {}
    if config.api_key:
        headers["Authorization"] = f"Bearer {config.api_key}"
    url = config.base_url.rstrip("/") + "/embeddings"

    owns = http_client is None
    client = http_client or httpx.AsyncClient(timeout=config.timeout_s)
    try:
        resp = await client.post(url, json=payload, headers=headers)
        resp.raise_for_status()
        data = resp.json()["data"]
        # 按 index 排序,保证与输入顺序一致
        data.sort(key=lambda d: d["index"])
        return [d["embedding"] for d in data]
    finally:
        if owns:
            await client.aclose()


class RemoteEmbeddingProvider:
    """OpenAI 兼容端点 provider。dim 由配置给定(API 不便探测)。"""

    def __init__(self, config: EmbeddingConfig, dim: int):
        self._config = config
        self._dim = dim

    @property
    def dim(self) -> int:
        return self._dim

    async def embed(self, texts: list[str]) -> list[list[float]]:
        return await embed_texts(texts, self._config)


class LocalEmbeddingProvider:
    """SentenceTransformer 本地 provider。维度由模型自动决定。

    模型加载较重(首次会下载),应在应用启动时构造一次并复用。
    encode 是同步 CPU 任务,放到线程池避免阻塞事件循环。
    """

    def __init__(self, model_name: str):
        from sentence_transformers import SentenceTransformer

        self._model = SentenceTransformer(model_name)
        # 新版库把 get_sentence_embedding_dimension 改名为 get_embedding_dimension
        get_dim = getattr(self._model, "get_embedding_dimension", None) or (
            self._model.get_sentence_embedding_dimension
        )
        self._dim = int(get_dim())

    @property
    def dim(self) -> int:
        return self._dim

    async def embed(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []

        def _encode() -> list[list[float]]:
            vecs = self._model.encode(texts, normalize_embeddings=True)
            return [v.tolist() for v in vecs]

        return await asyncio.to_thread(_encode)


def get_embedder(
    provider: str,
    model: str,
    *,
    base_url: str = "",
    api_key: str = "",
    dim: int = 1536,
) -> EmbeddingProvider:
    """按配置构造 embedder。应在启动时调一次并复用(local 会加载模型)。"""
    if provider == "local":
        return LocalEmbeddingProvider(model)
    if provider == "remote":
        cfg = EmbeddingConfig(base_url=base_url, api_key=api_key, model=model)
        return RemoteEmbeddingProvider(cfg, dim)
    raise ValueError(f"未知 embedding provider: {provider}")
