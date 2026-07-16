"""把版本化 benchmark 表语义写入既有 Wiki 页面，并可重建该页向量索引。"""

from __future__ import annotations

import argparse
import asyncio

from app.config import get_settings
from app.infra.db.base import make_engine, make_session_factory
from app.infra.repo_sql import SqlWikiRepository
from app.infra.vectors.milvus import MilvusVectorStore
from app.services.agent.benchmark import load_suite
from app.services.embedding import get_embedder
from app.services.semantic_model import apply_semantic_model


async def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("suite")
    parser.add_argument("--apply", action="store_true", help="确认写入 Wiki；默认只预检")
    parser.add_argument("--index", action="store_true", help="写入后重建向量索引")
    args = parser.parse_args()

    suite = load_suite(args.suite)
    settings = get_settings()
    engine = make_engine(settings.database_url)
    repo = SqlWikiRepository(make_session_factory(engine))
    try:
        from uuid import UUID

        project_id = UUID(suite.project_id)
        prepared = []
        for table in suite.tables:
            page = await repo.get_page(project_id, table.slug)
            if page is None:
                raise RuntimeError(f"Wiki 页面不存在:{table.slug}")
            prepared.append((page, table.semantic_model))
            print(f"READY {table.slug} v{page.version} columns={len(table.semantic_model.get('columns', []))}")

        if not args.apply:
            print("DRY-RUN：加 --apply 才会写入")
            return

        saved_pages = []
        for page, semantic_model in prepared:
            frontmatter = dict(page.frontmatter or {})
            frontmatter["semantic_model"] = semantic_model
            updated = page.model_copy(update={
                "frontmatter": frontmatter,
                "body": apply_semantic_model(page.body, semantic_model),
            })
            saved = await repo.upsert_page(
                updated, expected_version=page.version,
                editor="agent-benchmark", reason=f"benchmark:{suite.suite_id}:v{suite.version}",
            )
            saved_pages.append(saved)
            print(f"APPLIED {saved.slug} v{saved.version}")

        if args.index:
            embedder = get_embedder(
                settings.embedding_provider, settings.embedding_model,
                base_url=settings.embedding_base_url,
                api_key=settings.embedding_api_key, dim=settings.embedding_dim,
            )
            vectors = MilvusVectorStore(
                settings.milvus_uri,
                f"{settings.milvus_collection}_{embedder.dim}",
                embedder.dim,
            )
            from app.services.ingest.pipeline import _index_page

            for page in saved_pages:
                await _index_page(vectors, embedder, project_id, page)
                print(f"INDEXED {page.slug}")
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
