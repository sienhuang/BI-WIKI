"""临时脚本:读 测试V2.xlsx 的 chatbi_base question 列,逐条走后端 chat_stream,
把问答写进指定对话(f58adeba),并导出 测试V2_answers.xlsx 便于并排查看。

直调 chat_stream(HTTP 端点的同一逻辑),绕开 MOA 鉴权;检索/LLM/向量库与线上一致。
"""

from __future__ import annotations

import asyncio
import json
from uuid import UUID

import openpyxl

from app.config import get_settings
from app.infra.db.base import make_engine, make_session_factory
from app.infra.repo_sql import SqlWikiRepository
from app.infra.vectors.milvus import MilvusVectorStore
from app.services.chat import chat_stream
from app.services.embedding import get_embedder
from app.services.llm.client import complete as llm_complete
from app.services.llm.client import config_from_settings
from app.services.llm.client import stream_chat as llm_stream

import os

SRC = "/Users/huangsien/Downloads/测试V2.xlsx"
SHEET = os.environ.get("SHEET", "chatbi_base")
OUT_XLSX = os.environ.get("OUT_XLSX", "/Users/huangsien/Downloads/测试V2_answers.xlsx")
OUT_JSONL = os.environ.get("OUT_JSONL", "/Users/huangsien/Downloads/测试V2_answers.jsonl")
PROJECT_ID = UUID("6059128c-cd95-49af-b05d-904a4c0a6698")
CONV_ID = UUID(os.environ.get("CONV_ID", "f58adeba-7e49-4697-8562-10e36f1a5962"))


def _load_questions() -> list[str]:
    wb = openpyxl.load_workbook(SRC, data_only=True)
    ws = wb[SHEET]
    hdr = [c.value for c in ws[1]]
    qcol = hdr.index("question") + 1
    out = []
    for r in range(2, ws.max_row + 1):
        v = ws.cell(r, qcol).value
        if v and str(v).strip():
            out.append(str(v).strip())
    return out


async def _ask(repo, vectors, embedder, cfg, query: str) -> tuple[str, list[dict]]:
    answer, refs, err = "", [], None
    async for ev in chat_stream(
        repo=repo, vectors=vectors, embedder=embedder, llm_config=cfg,
        project_id=PROJECT_ID, conversation_id=CONV_ID, query=query,
        llm_stream=llm_stream, llm_complete=llm_complete,
    ):
        t = ev.get("type")
        if t == "references":
            refs = ev.get("items", [])
        elif t == "token":
            answer += ev.get("text", "")
        elif t == "error":
            err = ev.get("message", "unknown")
    if err and not answer:
        answer = f"[ERROR] {err}"
    return answer, refs


async def main() -> None:
    s = get_settings()
    eng = make_engine(s.database_url)
    sf = make_session_factory(eng)
    repo = SqlWikiRepository(sf)
    embedder = get_embedder(
        s.embedding_provider, s.embedding_model,
        base_url=s.embedding_base_url, api_key=s.embedding_api_key, dim=s.embedding_dim,
    )
    vectors = MilvusVectorStore(
        s.milvus_uri, f"{s.milvus_collection}_{embedder.dim}", embedder.dim
    )
    cfg = config_from_settings()

    conv = await repo.get_conversation(PROJECT_ID, CONV_ID)
    if conv is None:
        print(f"FATAL: 对话 {CONV_ID} 不在项目 {PROJECT_ID} 下,终止", flush=True)
        await eng.dispose()
        return

    questions = _load_questions()
    import os
    limit = int(os.environ.get("LIMIT", "0") or 0)
    if limit > 0:
        questions = questions[:limit]
    print(f"START: {len(questions)} 个问题 → 对话 {CONV_ID}", flush=True)

    results = []
    open(OUT_JSONL, "w").close()  # 清空
    for i, q in enumerate(questions, 1):
        try:
            answer, refs = await _ask(repo, vectors, embedder, cfg, q)
        except Exception as e:  # noqa: BLE001
            answer, refs = f"[EXC] {e}", []
        row = {
            "num": i, "question": q, "answer": answer,
            "ref_count": len(refs), "ref_slugs": ",".join(r.get("slug", "") for r in refs),
        }
        results.append(row)
        with open(OUT_JSONL, "a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        tag = "ERR" if answer.startswith(("[ERROR]", "[EXC]")) else "ok"
        print(f"[{i}/{len(questions)}] {tag} ans_len={len(answer)} refs={len(refs)} :: {q[:36]}", flush=True)

    # 导出 xlsx
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "chatbi_base_answers"
    ws.append(["num", "question", "answer", "ref_count", "ref_slugs"])
    for r in results:
        ws.append([r["num"], r["question"], r["answer"], r["ref_count"], r["ref_slugs"]])
    wb.save(OUT_XLSX)
    errs = sum(1 for r in results if r["answer"].startswith(("[ERROR]", "[EXC]")))
    print(f"DONE: {len(results)} 条,错误 {errs} 条 → {OUT_XLSX}", flush=True)
    await eng.dispose()


if __name__ == "__main__":
    asyncio.run(main())
