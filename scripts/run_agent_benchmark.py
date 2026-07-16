"""运行版本化 BI Agent 基准集；结果打印为 JSON，可用 --output 另存。"""

from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path
from uuid import UUID

from app.config import get_settings
from app.infra.db.base import make_engine, make_session_factory
from app.infra.repo_sql import SqlWikiRepository
from app.infra.vectors.milvus import MilvusVectorStore
from app.services.agent.benchmark import load_suite, report_json, run_benchmark
from app.services.agent.orchestrator import suggest_sql
from app.services.agent.sql_gateway import mtbi_cli_executor
from app.services.embedding import get_embedder
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import complete, config_from_settings


async def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("suite")
    parser.add_argument("--execute", action="store_true", help="执行 suite 中 execute=true 的题")
    parser.add_argument(
        "--gold", action="store_true",
        help="用人工 gold_sql 代替 LLM 生成，只验证接地/护栏/执行；不计作模型成绩",
    )
    parser.add_argument("--case", help="只运行指定 case id")
    parser.add_argument("--output", help="报告 JSON 输出路径")
    args = parser.parse_args()

    suite = load_suite(args.suite)
    if args.case:
        suite.cases = [case for case in suite.cases if case.id == args.case]
        if not suite.cases:
            raise SystemExit(f"case 不存在:{args.case}")

    settings = get_settings()
    if args.execute:
        # 只在本 CLI 进程显式开启；每题仍受 SQL 白名单、只读、LIMIT 和超时护栏约束。
        settings.agent_execute_enabled = True
    engine = make_engine(settings.database_url)
    repo = SqlWikiRepository(make_session_factory(engine))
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
    project_id = UUID(suite.project_id)
    prompts = PromptRegistry(repo)
    llm_config = config_from_settings()

    async def ask(case):
        async def gold_complete(config, messages):
            system = messages[0].content if messages else ""
            if "NL2SQL" in system:
                return json.dumps({"sql": case.gold_sql, "explanation": "人工金标 SQL 基线"})
            if "查询改写器" in system:
                return case.question
            return "人工金标基线已基于真实查询结果完成。"

        executor = mtbi_cli_executor if args.execute and case.execute else None
        return await suggest_sql(
            repo=repo, vectors=vectors, embedder=embedder,
            llm_complete=gold_complete if args.gold else complete,
            llm_config=llm_config, prompts=prompts,
            project_id=project_id, question=case.question,
            max_tables=settings.agent_max_tables, row_limit=settings.agent_sql_row_limit,
            executor=executor,
        )

    try:
        report = await run_benchmark(
            suite, ask, require_execution=args.execute,
        )
        text = report_json(report)
        print(text)
        if args.output:
            Path(args.output).write_text(text + "\n", encoding="utf-8")
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
