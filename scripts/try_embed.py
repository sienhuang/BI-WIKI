"""验证 embedding(本地 SentenceTransformer 或远程端点)。

用法:
    python scripts/try_embed.py

读取 .env 的 EMBEDDING_PROVIDER / EMBEDDING_MODEL 等。
local 首次运行会下载模型(联网)。换成你本地模型路径就纯离线。
"""

import asyncio

from app.config import get_settings
from app.services.embedding import get_embedder


async def main() -> None:
    s = get_settings()
    print(f"provider={s.embedding_provider} model={s.embedding_model}")
    embedder = get_embedder(
        s.embedding_provider,
        s.embedding_model,
        base_url=s.embedding_base_url,
        api_key=s.embedding_api_key,
        dim=s.embedding_dim,
    )
    print(f"dim = {embedder.dim}")

    texts = ["OpenAI 是一家人工智能公司", "今天天气不错"]
    vecs = await embedder.embed(texts)
    print(f"embedded {len(vecs)} 段,每段维度 {len(vecs[0])}")
    print(f"vec[0][:5] = {[round(x, 4) for x in vecs[0][:5]]}")

    # 简单相似度自检:同句更相近
    import math

    def cos(a, b):
        return sum(x * y for x, y in zip(a, b)) / (
            math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
        )

    again = await embedder.embed(["一家做 AI 的公司"])
    print(f"'AI 公司' vs 句1 相似度 = {cos(again[0], vecs[0]):.4f}")
    print(f"'AI 公司' vs 句2 相似度 = {cos(again[0], vecs[1]):.4f}")


if __name__ == "__main__":
    asyncio.run(main())
