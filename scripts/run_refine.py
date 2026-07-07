"""独立运行知识库二次提炼 / 表语义建模(不经 web 进程,免被 uvicorn --reload 杀掉)。

长任务(全量 modeling / refine)务必用这个脚本跑,而不是前端按钮:
前端按钮的任务跑在 web 进程内存里,改后端文件触发 --reload 就会被杀(残留 running 僵尸)。

用法:
  uv run python scripts/run_refine.py --project <PID> --mode modeling
  uv run python scripts/run_refine.py --project <PID> --mode modeling --limit 50      # 先试 50 张
  uv run python scripts/run_refine.py --project <PID> --mode refine --budget 500000000 --concurrency 8
  uv run python scripts/run_refine.py --project <PID> --mode governance
"""

from __future__ import annotations

import argparse
import asyncio
import sys
from uuid import UUID

from app.config import get_settings
from app.infra.db.base import make_engine, make_session_factory
from app.infra.repo_sql import SqlWikiRepository
from app.infra.vectors.milvus import MilvusVectorStore
from app.services.embedding import get_embedder
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import complete as default_complete
from app.services.llm.client import config_from_settings
from app.services.refine.agent import RefineAgent


async def _amain(args) -> None:
    s = get_settings()
    repo = SqlWikiRepository(make_session_factory(make_engine()))
    embedder = get_embedder(
        s.embedding_provider, s.embedding_model,
        base_url=s.embedding_base_url, api_key=s.embedding_api_key, dim=s.embedding_dim,
    )
    vectors = MilvusVectorStore(s.milvus_uri, f"{s.milvus_collection}_{embedder.dim}", embedder.dim)
    agent = RefineAgent(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=default_complete, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo),
    )

    pid = UUID(args.project)
    budget = args.budget if args.budget is not None else s.refine_budget_tokens
    conc = args.concurrency if args.concurrency is not None else s.refine_concurrency
    limit = args.limit or None

    async def progress(msg: str) -> None:
        print(f"  · {msg}", flush=True)

    print(f"[{args.mode}] project={pid} budget={budget} concurrency={conc} limit={limit or '全量'}")
    if args.mode == "governance":
        res = await agent.run_governance(pid, on_progress=progress)
    elif args.mode == "refine":
        res = await agent.run_refine(
            pid, budget_tokens=budget, concurrency=conc, max_clusters=limit, on_progress=progress
        )
    elif args.mode == "modeling":
        res = await agent.run_modeling(
            pid, budget_tokens=budget, concurrency=conc, max_tables=limit, on_progress=progress
        )
    elif args.mode == "metric_modeling":
        res = await agent.run_metric_modeling(
            pid, budget_tokens=budget, concurrency=conc, max_tables=limit, on_progress=progress
        )
    else:
        print(f"未知 mode: {args.mode}", file=sys.stderr)
        sys.exit(2)

    print("\n=== 完成 ===")
    print(f"  scanned={res.scanned} modeled={res.modeled} findings={len(res.findings)} "
          f"reviews={res.reviews} backfed={res.backfed} processed={res.processed} budget_hit={res.budget_hit}")
    if res.budget_hit:
        print("  ⚠️ 预算用尽,未覆盖全部 —— 加大 --budget 或分批多跑几轮")


def main() -> None:
    p = argparse.ArgumentParser(description="独立跑 refine / modeling / governance")
    p.add_argument("--project", required=True, help="项目 UUID")
    p.add_argument("--mode", default="modeling",
                   choices=["governance", "refine", "modeling", "metric_modeling"])
    p.add_argument("--limit", type=int, default=0, help=">0 只跑前 N 个高优先级 簇/表(0=全量)")
    p.add_argument("--budget", type=int, default=None, help="token 预算(默认取 config)")
    p.add_argument("--concurrency", type=int, default=None, help="并发(默认取 config)")
    asyncio.run(_amain(p.parse_args()))


if __name__ == "__main__":
    main()
