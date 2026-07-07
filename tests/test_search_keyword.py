"""分词 + 关键词检索测试。"""

from __future__ import annotations

from app.domain.models import Page
from app.services.search.tokenize import tokenize


def test_tokenize_ascii_and_cjk():
    toks = tokenize("Spark 数据仓库")
    assert "spark" in toks
    assert "数据" in toks and "据仓" in toks and "仓库" in toks  # bigram


async def test_keyword_search_ranks_title_higher(repo, project_id):
    await repo.upsert_page(
        Page(project_id=project_id, slug="celeborn", type="entity",
             title="Apache Celeborn", body="远程 shuffle 服务")
    )
    await repo.upsert_page(
        Page(project_id=project_id, slug="other", type="concept",
             title="数据仓库", body="提到 celeborn 一次")
    )

    hits = await repo.keyword_search(project_id, "celeborn", limit=10)
    assert hits[0].page.slug == "celeborn"  # 标题命中,排第一
    assert hits[0].score > hits[1].score


async def test_keyword_search_no_match(repo, project_id):
    await repo.upsert_page(
        Page(project_id=project_id, slug="a", type="entity", title="A", body="x")
    )
    assert await repo.keyword_search(project_id, "完全不相关的查询", limit=10) == []


async def test_exact_phrase_beats_fragment_hits(repo, project_id):
    """整段精准命中应压过零散碎片命中(用户诉求:精准匹配权重最高)。"""
    # exact 页:标题正好等于整段查询;frag 页:把各片段都堆在正文里(碎片命中多)
    await repo.upsert_page(
        Page(project_id=project_id, slug="exact", type="entity",
             title="ml_ods.gameserver_login", body="登录表")
    )
    await repo.upsert_page(
        Page(project_id=project_id, slug="frag", type="concept",
             title="杂项", body="ml ods gameserver login 全是零散片段反复出现 ml ods login")
    )
    # query 经分词会被打散成 ml/ods/gameserver/login,但 exact_query 保留整段
    hits = await repo.keyword_search(
        project_id, "ml ods gameserver login", limit=10,
        exact_query="ml_ods.gameserver_login",
    )
    assert hits[0].page.slug == "exact"          # 整段精准命中排第一
    assert hits[0].score > hits[1].score


async def test_exact_query_pulls_in_token_sparse_page(repo, project_id):
    """整段命中但分词稀疏的页,也应被精准匹配条件捞回(不被漏掉)。"""
    await repo.upsert_page(
        Page(project_id=project_id, slug="only-phrase", type="entity",
             title="无尽对决登录明细", body="x")
    )
    # 改写串里没有任何能命中该页的 token,但 exact_query 整段在标题里
    hits = await repo.keyword_search(
        project_id, "zzzz9999", limit=10, exact_query="无尽对决登录明细"
    )
    assert any(h.page.slug == "only-phrase" for h in hits)
