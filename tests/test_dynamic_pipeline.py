"""动态 Ingest Pipeline(DB 可配 prompt / recipe)端到端验证。

覆盖:① DB prompt 覆盖在 ingest 里生效 ② DB recipe 覆盖改变流程 ③ 版本/activate
④ resolver 优先级(项目 active → 代码兜底)⑤ CRUD API。
"""

from __future__ import annotations

import pytest_asyncio

from app.domain.models import Project, Source
from app.services.ingest.context import IngestContext, Services
from app.services.ingest.pipeline import ingest_source
from app.services.ingest.steps import classify as clsmod
from app.services.llm.types import LLMConfig

GENERATION = """---FILE: wiki/entities/openai.md---
---
type: entity
title: OpenAI
---
做 AI 的公司。
---END FILE---
"""


class RecordingLLM:
    """记录每次调用的 system prompt(messages[0]),按序返回预设响应。"""

    def __init__(self, responses: list[str]):
        self.responses = responses
        self.calls = 0
        self.system_prompts: list[str] = []

    async def __call__(self, config, messages) -> str:
        self.system_prompts.append(messages[0].content)
        idx = self.calls
        self.calls += 1
        return self.responses[idx]


@pytest_asyncio.fixture
async def doc_source(repo, store, project_id) -> Source:
    key = f"{project_id}/hash/note.txt"
    await store.put(key, "一篇关于 OpenAI 的文章".encode())
    return await repo.create_source(
        Source(project_id=project_id, filename="note.txt", object_key=key, hash="h-doc")
    )


# ── ① DB prompt 覆盖在 ingest 里生效 ──
async def test_db_prompt_override_used_in_ingest(repo, store, project_id, doc_source):
    await repo.upsert_prompt(project_id, "analysis", body="CUSTOM_ANALYSIS_PROMPT")
    llm = RecordingLLM(["[分析]", GENERATION])
    await ingest_source(
        repo=repo, store=store, llm_config=LLMConfig(),
        project_id=project_id, source_id=doc_source.id, llm_complete=llm,
    )
    # 第 1 次调用(analyze)用了 DB 覆盖;第 2 次(generate)未覆盖 → 走代码默认(不等于自定义)
    assert llm.system_prompts[0] == "CUSTOM_ANALYSIS_PROMPT"
    assert llm.system_prompts[1] != "CUSTOM_ANALYSIS_PROMPT"


async def test_prompt_template_var_substitution(repo, store, project_id, doc_source):
    # 模板里的 {source_filename} 应被渲染
    await repo.upsert_prompt(project_id, "generation", body="GEN for {source_filename}")
    llm = RecordingLLM(["[分析]", GENERATION])
    await ingest_source(
        repo=repo, store=store, llm_config=LLMConfig(),
        project_id=project_id, source_id=doc_source.id, llm_complete=llm,
    )
    assert llm.system_prompts[1] == "GEN for note.txt"


# ── ② DB recipe 覆盖改变流程(去掉 analyze 步)──
async def test_db_recipe_override_changes_flow(repo, store, project_id, doc_source):
    await repo.upsert_recipe(
        project_id,
        "document",
        {"steps": [
            {"use": "extract"}, {"use": "classify"}, {"use": "generate"},
            {"use": "parse"}, {"use": "persist"}, {"use": "reviews"},
        ]},
    )
    llm = RecordingLLM([GENERATION])  # analyze 被去掉 → 只剩 generate 一次 LLM 调用
    result = await ingest_source(
        repo=repo, store=store, llm_config=LLMConfig(),
        project_id=project_id, source_id=doc_source.id, llm_complete=llm,
    )
    assert llm.calls == 1
    assert result.analysis_chars == 0   # 没跑分析
    assert result.page_count == 1       # 仍正常落库


# ── ③ 版本 + activate ──
async def test_prompt_versioning_and_activate(repo, project_id):
    v1 = await repo.upsert_prompt(project_id, "analysis", body="P1")
    v2 = await repo.upsert_prompt(project_id, "analysis", body="P2")
    assert (v1.version, v2.version) == (1, 2)
    assert (await repo.get_active_prompt(project_id, "analysis")).body == "P2"  # 最新即 active
    await repo.activate_prompt(project_id, "analysis", v1.version)
    assert (await repo.get_active_prompt(project_id, "analysis")).body == "P1"  # 切回 v1


# ── ④ resolver 优先级:未配 → None(由 registry 兜底代码常量)──
async def test_resolver_falls_back_when_unset(repo, project_id):
    assert await repo.get_active_prompt(project_id, "analysis") is None
    assert await repo.get_recipe(project_id, "document") is None


# ── ⑤ CRUD API ──
@pytest_asyncio.fixture
async def api_project(client) -> str:
    r = await client.post("/api/v1/projects", json={"name": "dyn-proj"})
    return r.json()["id"]


async def test_prompt_crud_api(client, api_project):
    base = f"/api/v1/projects/{api_project}"
    # 域枚举:pipeline/chat/search/eval 都在
    cats = (await client.get(f"{base}/prompt-categories")).json()
    assert {"pipeline", "chat", "search", "eval"} <= set(cats)
    assert "analysis" in cats["pipeline"] and "system" in cats["chat"]
    # 初始:无覆盖 → code-default(路由含 category)
    r = await client.get(f"{base}/prompts/pipeline/analysis")
    assert r.status_code == 200 and r.json()["source"] == "code-default"
    # PUT 覆盖
    r = await client.put(f"{base}/prompts/pipeline/analysis", json={"body": "API_CUSTOM", "notes": "试"})
    assert r.status_code == 200 and r.json()["version"] == 1
    # GET 现在返回项目覆盖
    r = await client.get(f"{base}/prompts/pipeline/analysis")
    assert r.json()["source"] == "project" and r.json()["body"] == "API_CUSTOM"
    # 未知 key → 404
    assert (await client.get(f"{base}/prompts/pipeline/nope")).status_code == 404
    # pipeline 的 user 侧 key 可在线改
    r = await client.put(f"{base}/prompts/pipeline/table_enrich_user", json={"body": "表页:{body}"})
    assert r.status_code == 200
    assert (await client.get(f"{base}/prompts/pipeline/table_enrich_user")).json()["body"] == "表页:{body}"
    # 非-pipeline 域(chat)同样可在线改 + 落同一张表
    r = await client.get(f"{base}/prompts/chat/system")
    assert r.status_code == 200 and r.json()["source"] == "code-default"
    r = await client.put(f"{base}/prompts/chat/system", json={"body": "自定义问答提示:{context}"})
    assert r.status_code == 200
    r = await client.get(f"{base}/prompts/chat/system")
    assert r.json()["source"] == "project" and r.json()["body"] == "自定义问答提示:{context}"
    # 同名 key 在不同域互不串(eval 无 'analysis')
    assert (await client.get(f"{base}/prompts/eval/analysis")).status_code == 404


async def test_recipe_crud_api(client, api_project):
    base = f"/api/v1/projects/{api_project}"
    # 默认 recipe 来自代码
    r = await client.get(f"{base}/recipes/document")
    assert r.status_code == 200 and r.json()["source"] == "code-default"
    assert r.json()["spec"]["steps"][0]["use"] == "extract"
    # PUT 自定义
    spec = {"steps": [{"use": "extract"}, {"use": "classify"}, {"use": "persist"}]}
    r = await client.put(f"{base}/recipes/document", json={"spec": spec})
    assert r.status_code == 200
    r = await client.get(f"{base}/recipes/document")
    assert r.json()["source"] == "project" and len(r.json()["spec"]["steps"]) == 3
    # 空 steps → 422
    assert (await client.put(f"{base}/recipes/x", json={"spec": {"steps": []}})).status_code == 422
    # 未知且无 DB → 404
    assert (await client.get(f"{base}/recipes/unknown")).status_code == 404


# ── ⑥ classify:规则 + LLM 兜底 ──
def _classify_ctx(text: str, filename: str, llm) -> IngestContext:
    project = Project(name="p")
    source = Source(project_id=project.id, filename=filename, object_key="k", hash="h")
    svc = Services(repo=None, store=None, llm_complete=llm, llm_config=LLMConfig())
    ctx = IngestContext(project=project, source=source, svc=svc)
    ctx.text = text
    return ctx


async def test_classify_rule_only_no_llm():
    llm = RecordingLLM([])
    ctx = _classify_ctx("纯文本", "note.txt", llm)
    await clsmod.classify(ctx, {})           # 默认 llm_fallback=False
    assert ctx.route == "document" and llm.calls == 0


async def test_classify_table_high_confidence_skips_llm():
    llm = RecordingLLM([])
    ctx = _classify_ctx('[{"databaseName":"d","tableName":"t","columns":[]}]', "x.md", llm)
    await clsmod.classify(ctx, {"llm_fallback": True})   # 规则 1.0 → 即便开兜底也不问 LLM
    assert ctx.route == "table-json" and llm.calls == 0


async def test_classify_llm_fallback_and_cache():
    clsmod._LLM_CACHE.clear()
    llm = RecordingLLM(["table-json"])
    ctx = _classify_ctx("含糊内容", "note.txt", llm)   # txt 规则置信 0.5 < 0.8
    await clsmod.classify(ctx, {"llm_fallback": True})
    assert ctx.route == "table-json" and llm.calls == 1
    # 同签名再来 → 命中缓存,不再调 LLM
    ctx2 = _classify_ctx("含糊内容", "note.txt", llm)
    await clsmod.classify(ctx2, {"llm_fallback": True})
    assert ctx2.route == "table-json" and llm.calls == 1


async def test_classify_llm_invalid_output_falls_back():
    clsmod._LLM_CACHE.clear()
    llm = RecordingLLM(["不存在的路由"])
    ctx = _classify_ctx("含糊内容2", "note.txt", llm)
    await clsmod.classify(ctx, {"llm_fallback": True})
    assert ctx.route == "document" and llm.calls == 1   # 非法输出 → 回退规则结果
