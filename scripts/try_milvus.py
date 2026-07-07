"""验证真实 Milvus 连通性 + 建集合 + 写入 + 检索。

用法(项目根、激活 venv 后):
    python scripts/try_milvus.py

读取 .env 的 MILVUS_URI / MILVUS_COLLECTION / EMBEDDING_DIM。
"""

import asyncio

from app.config import get_settings
from app.infra.vectors.base import ChunkVector
from app.infra.vectors.milvus import MilvusVectorStore


async def main() -> None:
    s = get_settings()
    dim = s.embedding_dim
    print(f"连接 Milvus: {s.milvus_uri},collection={s.milvus_collection},dim={dim}")

    store = MilvusVectorStore(s.milvus_uri, s.milvus_collection, dim)
    print("集合就绪 ✅")

    # 造两个简单向量(第 0 维不同),验证写入与检索
    v1 = [1.0] + [0.0] * (dim - 1)
    v2 = [0.0, 1.0] + [0.0] * (dim - 2)
    await store.upsert_chunks(
        "demo-project",
        "demo-page",
        [
            ChunkVector(chunk_index=0, heading="", text="第一块", vector=v1),
            ChunkVector(chunk_index=1, heading="", text="第二块", vector=v2),
        ],
    )
    print("写入完成 ✅")

    hits = await store.search("demo-project", v1, top_k=2)
    print("检索结果:")
    for h in hits:
        print(f"  page={h.page_id} chunk={h.chunk_index} score={h.score:.4f}")

    await store.delete_page("demo-project", "demo-page")
    print("清理完成 ✅")


if __name__ == "__main__":
    asyncio.run(main())
