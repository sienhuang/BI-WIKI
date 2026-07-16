"""页面重要度权重:自动派生 + 两路检索当下就折进打分 + min_weight 过滤。"""

from __future__ import annotations

from app.domain.models import Page
from app.infra.vectors.base import ChunkVector
from app.infra.vectors.memory import MemoryVectorStore
from app.services.ingest.table_render import _auto_weight
from app.services.search.hybrid import hybrid_search


# ── 自动派生 ──
def test_auto_weight_env_ordering():
    meta = {"partition_row_count": 100}
    prod = _auto_weight("ml_ods", meta, 0)
    aliyun = _auto_weight("ml_ods_aliyun", meta, 0)
    dev = _auto_weight("ml_ods_dev", meta, 0)
    test = _auto_weight("ml_ods_test", meta, 0)
    temp = _auto_weight("ml_temp", meta, 0)
    assert prod > aliyun > dev > test > temp
    assert prod == 1.0 and temp == 0.15


def test_auto_weight_lineage_and_volume():
    base = _auto_weight("ml_ods", {"partition_row_count": 100}, 0)
    cored = _auto_weight("ml_ods", {"partition_row_count": 100}, 10)   # 有上下游 → 更核心
    big = _auto_weight("ml_ods", {"partition_row_count": 1_000_000}, 0)  # 大表
    assert cored > base and big > base
    assert _auto_weight("ml_ods", {}, 0) <= 2.0  # 上界


# ── 落库:weight 列从 frontmatter 派生(weight_pin 优先)──
async def test_upsert_derives_weight(repo, project_id):
    p = await repo.upsert_page(Page(
        project_id=project_id, slug="a", type="entity", title="a", body="b",
        frontmatter={"weight": 0.4}), reason="m")
    assert p.weight == 0.4
    p2 = await repo.upsert_page(Page(
        project_id=project_id, slug="b", type="entity", title="b", body="b",
        frontmatter={"weight": 0.4, "weight_pin": 2.0}), reason="m")
    assert p2.weight == 2.0  # 手动置顶覆盖自动
    assert (await repo.get_page(project_id, "a")).weight == 0.4


# ── 关键词路:weight 折进分 + min_weight 过滤 ──
async def test_keyword_search_weight(repo, project_id):
    await repo.upsert_page(Page(project_id=project_id, slug="ml_ods.t", type="entity",
        title="ml_ods.t", body="登录 dau 表", frontmatter={"weight": 1.0}), reason="m")
    await repo.upsert_page(Page(project_id=project_id, slug="ml_ods_dev.t", type="entity",
        title="ml_ods_dev.t", body="登录 dau 表", frontmatter={"weight": 0.4}), reason="m")

    res = await repo.keyword_search(project_id, "登录", 10)
    slugs = [sp.page.slug for sp in res]
    assert slugs.index("ml_ods.t") < slugs.index("ml_ods_dev.t")  # prod 折权后靠前

    res2 = await repo.keyword_search(project_id, "登录", 10, min_weight=0.5)
    assert all(sp.page.slug != "ml_ods_dev.t" for sp in res2)  # 低权被 SQL 挡掉


async def test_explicit_identifier_beats_high_authority_noise(repo, project_id):
    """显式点名 benchmark 时，低权测试表仍应压过含大量普通查询词的生产页。"""
    await repo.upsert_page(Page(
        project_id=project_id, slug="bi_test.login_benchmark", type="entity",
        title="bi_test.login_benchmark", body="登录基准表", frontmatter={"weight": 0.3},
    ))
    await repo.upsert_page(Page(
        project_id=project_id, slug="prod.login", type="entity", title="生产登录汇总",
        body="登录 DAU 日期 次数 分区 活跃 用户", frontmatter={"weight": 1.4},
    ))

    result = await repo.keyword_search(
        project_id, "benchmark 登录 DAU 日期 次数 分区", 10,
        exact_query="benchmark 登录 DAU 日期 次数 分区",
    )
    assert result[0].page.slug == "bi_test.login_benchmark"


async def test_hybrid_keeps_identifier_priority_after_authority_weight(
    repo, project_id, vectors, embedder,
):
    await repo.upsert_page(Page(
        project_id=project_id, slug="bi_test.login_benchmark", type="entity",
        title="bi_test.login_benchmark", body="登录基准表", frontmatter={"weight": 0.3},
    ))
    await repo.upsert_page(Page(
        project_id=project_id, slug="prod.login", type="entity", title="生产登录汇总",
        body="登录 DAU 日期 次数 分区 活跃 用户", frontmatter={"weight": 1.4},
    ))

    result = await hybrid_search(
        repo=repo, vectors=vectors, embedder=embedder, project_id=project_id,
        query="benchmark 登录 DAU 日期 次数 分区", limit=10,
        exact_query="benchmark 登录 DAU 日期 次数 分区",
    )
    assert result[0].slug == "bi_test.login_benchmark"


# ── 向量路:weight 折进余弦 + min_weight 过滤 ──
async def test_memory_vector_weight():
    vs = MemoryVectorStore()
    await vs.upsert_chunks("p", "A", [ChunkVector(chunk_index=0, heading="", text="x", vector=[1.0, 0.0], weight=1.0)])
    await vs.upsert_chunks("p", "B", [ChunkVector(chunk_index=0, heading="", text="x", vector=[1.0, 0.0], weight=0.3)])

    hits = await vs.search("p", [1.0, 0.0], 10)
    assert hits[0].page_id == "A"  # 同余弦,权重高者靠前

    hits2 = await vs.search("p", [1.0, 0.0], 10, min_weight=0.5)
    assert all(h.page_id != "B" for h in hits2)


# ── 端到端:同名表 prod 排在 dev 之前 ──
async def _index(repo, vectors, embedder, project_id, page: Page) -> None:
    saved = await repo.upsert_page(page, reason="m")
    vec = (await embedder.embed([saved.body]))[0]
    await vectors.upsert_chunks(str(project_id), str(saved.id),
        [ChunkVector(chunk_index=0, heading="", text=saved.body, vector=vec, weight=saved.weight)])


async def test_hybrid_prefers_high_weight(repo, vectors, embedder, project_id):
    body = "用户登录事件明细 登录 dau"
    await _index(repo, vectors, embedder, project_id, Page(project_id=project_id,
        slug="ml_ods.gameserver_login", type="entity", title="ml_ods.gameserver_login",
        body=body, frontmatter={"weight": 1.0}))
    await _index(repo, vectors, embedder, project_id, Page(project_id=project_id,
        slug="ml_ods_dev.gameserver_login", type="entity", title="ml_ods_dev.gameserver_login",
        body=body, frontmatter={"weight": 0.4}))

    hits = await hybrid_search(repo=repo, vectors=vectors, embedder=embedder,
        project_id=project_id, query="登录 dau", limit=5)
    slugs = [h.slug for h in hits]
    assert slugs.index("ml_ods.gameserver_login") < slugs.index("ml_ods_dev.gameserver_login")

    # min_weight 直接缩范围:0.4 的 dev 表被挡在检索之外
    hits2 = await hybrid_search(repo=repo, vectors=vectors, embedder=embedder,
        project_id=project_id, query="登录 dau", limit=5, min_weight=0.5)
    assert all(h.slug != "ml_ods_dev.gameserver_login" for h in hits2)
