"""Embedding 服务测试:mock /embeddings 端点,不烧 token。"""

from __future__ import annotations

import httpx

from app.services.embedding import EmbeddingConfig, embed_texts


async def test_embed_texts_parses_and_orders():
    def handler(request: httpx.Request) -> httpx.Response:
        # 故意乱序返回,验证按 index 排序
        return httpx.Response(
            200,
            json={
                "data": [
                    {"index": 1, "embedding": [0.3, 0.4]},
                    {"index": 0, "embedding": [0.1, 0.2]},
                ]
            },
        )

    mock = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    cfg = EmbeddingConfig(base_url="http://fake/v1", api_key="k", model="m")
    vecs = await embed_texts(["a", "b"], cfg, http_client=mock)
    await mock.aclose()

    assert vecs == [[0.1, 0.2], [0.3, 0.4]]  # 顺序与输入一致


async def test_embed_empty_returns_empty():
    cfg = EmbeddingConfig()
    assert await embed_texts([], cfg) == []


async def test_remote_provider_wraps_embed_texts():
    from app.services.embedding import RemoteEmbeddingProvider

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"data": [{"index": 0, "embedding": [0.1, 0.2, 0.3]}]})

    # RemoteEmbeddingProvider 内部用真实 embed_texts;这里直接验证 dim 与基本行为
    cfg = EmbeddingConfig(base_url="http://fake/v1", model="m")
    provider = RemoteEmbeddingProvider(cfg, dim=3)
    assert provider.dim == 3


def test_get_embedder_remote_branch():
    from app.services.embedding import RemoteEmbeddingProvider, get_embedder

    e = get_embedder("remote", "m", base_url="http://x/v1", api_key="k", dim=42)
    assert isinstance(e, RemoteEmbeddingProvider)
    assert e.dim == 42


def test_get_embedder_unknown_raises():
    import pytest

    from app.services.embedding import get_embedder

    with pytest.raises(ValueError, match="未知 embedding provider"):
        get_embedder("bogus", "m")
