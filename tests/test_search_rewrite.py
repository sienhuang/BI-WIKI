"""LLM 查询改写:用相关 concept 作上下文,把业务名展开成库名再检索。

rewrite_query 合并了「开关 + 改写」:默认按 SEARCH_REWRITE_ENABLED 把控;force=True 绕过开关强制改写。
"""

from __future__ import annotations

from app.domain.models import Page
from app.infra.vectors.base import ChunkVector
from app.services.llm.types import LLMConfig
from app.services.search.rewrite import rewrite_query


class FakeLLM:
    def __init__(self, reply: str):
        self.reply = reply
        self.seen_user = ""

    async def __call__(self, config, messages) -> str:
        self.seen_user = messages[-1].content
        return self.reply


async def _index(repo, vectors, embedder, project_id, page: Page) -> None:
    saved = await repo.upsert_page(page, reason="test")
    vec = (await embedder.embed([saved.body]))[0]
    await vectors.upsert_chunks(
        str(project_id), str(saved.id),
        [ChunkVector(chunk_index=0, heading="", text=saved.body, vector=vec)],
    )


async def test_rewrite_uses_concept_context(repo, vectors, embedder, project_id):
    # 业务词表 concept(自由文本,无固定格式)
    await _index(repo, vectors, embedder, project_id, Page(
        project_id=project_id, slug="行业词语", type="glossary", title="手工维护业务信息",
        body="决胜巅峰 无尽对决 Mobile Legends MLBB ML。游戏对应的 ODS 库:ml_ods(线上MLBB数据)。",
    ))
    llm = FakeLLM("决胜巅峰 mlbb ml_ods dau 登录 日活")

    rewritten, used = await rewrite_query(
        llm_complete=llm, llm_config=LLMConfig(),
        repo=repo, vectors=vectors, embedder=embedder,
        project_id=project_id, query="无尽对决 dau", force=True,
    )
    assert rewritten == "决胜巅峰 mlbb ml_ods dau 登录 日活"
    assert "行业词语" in used
    # 词表正文确实作为上下文喂给了 LLM
    assert "ml_ods" in llm.seen_user and "无尽对决 dau" in llm.seen_user


async def test_rewrite_no_concept_returns_original(repo, vectors, embedder, project_id):
    # 没有任何 concept → 原样返回,不调用 LLM 也安全(即便 force)
    called = {"n": 0}

    async def llm(config, messages):
        called["n"] += 1
        return "不应被调用"

    rewritten, used = await rewrite_query(
        llm_complete=llm, llm_config=LLMConfig(),
        repo=repo, vectors=vectors, embedder=embedder,
        project_id=project_id, query="无尽对决 dau", force=True,
    )
    assert rewritten == "无尽对决 dau" and used == [] and called["n"] == 0


async def test_rewrite_gated_by_env(repo, vectors, embedder, project_id, monkeypatch):
    """合并后的 rewrite_query 默认由后端开关把控:关→原样不调 LLM;开→走改写。"""
    await _index(repo, vectors, embedder, project_id, Page(
        project_id=project_id, slug="c1", type="glossary", title="词表",
        body="无尽对决 MLBB ml_ods。"))
    llm = FakeLLM("ml_ods 无尽对决 dau")

    import app.services.search.rewrite as rw

    # 关(默认):原样返回,不调用 LLM
    monkeypatch.setattr(rw.get_settings(), "search_rewrite_enabled", False, raising=False)
    q, used = await rewrite_query(
        llm_complete=llm, llm_config=LLMConfig(), repo=repo, vectors=vectors,
        embedder=embedder, project_id=project_id, query="无尽对决 dau")
    assert q == "无尽对决 dau" and used == []

    # 开:走改写
    monkeypatch.setattr(rw.get_settings(), "search_rewrite_enabled", True, raising=False)
    q2, used2 = await rewrite_query(
        llm_complete=llm, llm_config=LLMConfig(), repo=repo, vectors=vectors,
        embedder=embedder, project_id=project_id, query="无尽对决 dau")
    assert q2 == "ml_ods 无尽对决 dau" and "c1" in used2


async def test_rewrite_llm_failure_falls_back(repo, vectors, embedder, project_id):
    await _index(repo, vectors, embedder, project_id, Page(
        project_id=project_id, slug="c1", type="glossary", title="词表",
        body="无尽对决 MLBB ml_ods。",
    ))

    async def boom(config, messages):
        raise RuntimeError("LLM down")

    rewritten, used = await rewrite_query(
        llm_complete=boom, llm_config=LLMConfig(),
        repo=repo, vectors=vectors, embedder=embedder,
        project_id=project_id, query="无尽对决 dau", force=True,
    )
    assert rewritten == "无尽对决 dau"  # 失败降级为原查询
    assert "c1" in used               # 但上下文确实命中了 concept
