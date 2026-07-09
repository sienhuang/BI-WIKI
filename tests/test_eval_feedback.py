"""自进化① 阶段 A/B:eval → refine 靶向闭环单测。

覆盖:
  - analyze_run 归类边界:recall_hit=False → 缺页;非 False+低分+有 refs → 弱答;True/None/高分不进。
  - target_slugs:缺页取金标 expected_slugs;弱答取检索到的 refs。
  - propose_reviews:建「建页」/「富化」review、按 (类型,问题) 去重、max_reviews 截断。
  - 集成:缺页 review 走 apply_create_page 建页;弱答 review 走 apply_enrich_page 富化现有页。
"""

from __future__ import annotations

from app.domain.models import Page, ReviewItem, ReviewStatus
from app.domain.repository import PageFilter
from app.services.eval.feedback import analyze_run, propose_reviews
from app.services.eval.models import EvalItem, EvalResult, EvalRun
from app.services.eval.store import EvalStore
from app.services.review_apply import apply_create_page, apply_enrich_page


async def _seed_run(
    store: EvalStore, project_id, results: list[dict], folder_scores: dict | None = None
) -> EvalRun:
    """建一个 done 运行 + 若干题(item 带 expected_slugs)+ 逐题结果。

    results 每项:{question, recall_hit, expected_slugs?, score?, refs?, folder?}
    refs 传 slug 列表(简写),自动包成 [{"slug": s}, ...];folder_scores 直接落到运行聚合。
    """
    run = EvalRun(
        project_id=project_id, status="done", item_count=len(results),
        folder_scores=folder_scores or {},
    )
    await store.create_run(run)
    for r in results:
        item = await store.create_item(
            EvalItem(
                project_id=project_id,
                question=r["question"],
                expected_slugs=r.get("expected_slugs", []),
            )
        )
        await store.add_result(
            EvalResult(
                run_id=run.id,
                item_id=item.id,
                question=r["question"],
                folder=r.get("folder", "默认"),
                recall_hit=r.get("recall_hit"),
                score=r.get("score"),
                refs=[{"slug": s} for s in r.get("refs", [])],
            )
        )
    return run


async def _open_reviews_of(repo, project_id, rtype: str) -> list:
    reviews = await repo.list_reviews(project_id, ReviewStatus.open)
    return [r for r in reviews if r.type == rtype]


async def _open_missing_page_reviews(repo, project_id) -> list:
    return await _open_reviews_of(repo, project_id, "missing-page")


async def test_analyze_classifies_only_recall_miss(session_factory, project_id):
    store = EvalStore(session_factory)
    run = await _seed_run(store, project_id, [
        {"question": "Q缺", "recall_hit": False, "expected_slugs": ["db.x", "db.*"]},
        {"question": "Q中", "recall_hit": True, "expected_slugs": ["db.y"]},   # 命中 → 不进
        {"question": "Q无标", "recall_hit": None},                              # 无金标 → 不进
    ])

    weak = await analyze_run(store=store, project_id=project_id, run_id=run.id)

    assert [w.question for w in weak] == ["Q缺"]
    assert weak[0].kind == "missing-page"
    assert weak[0].target_slugs == ["db.x", "db.*"]   # 从对应 item 的 expected_slugs 取


async def test_analyze_ignores_unfinished_or_missing_run(session_factory, project_id):
    store = EvalStore(session_factory)
    running = EvalRun(project_id=project_id, status="running")
    await store.create_run(running)
    assert await analyze_run(store=store, project_id=project_id, run_id=running.id) == []
    # 不存在的运行
    assert await analyze_run(store=store, project_id=project_id, run_id=running.project_id) == []


async def test_propose_creates_missing_page_reviews_and_dedupes(session_factory, project_id, repo):
    store = EvalStore(session_factory)
    run = await _seed_run(store, project_id, [
        {"question": "无尽对决的日活怎么算", "recall_hit": False, "expected_slugs": ["mlbb.*"]},
        {"question": "退款政策是什么", "recall_hit": False, "expected_slugs": ["faq.refund"]},
        {"question": "命中题", "recall_hit": True, "expected_slugs": ["x.y"]},
    ])

    created = await propose_reviews(repo=repo, store=store, project_id=project_id, run_id=run.id)
    assert created == 2
    reviews = await _open_missing_page_reviews(repo, project_id)
    assert len(reviews) == 2
    rv = next(r for r in reviews if "无尽对决" in r.title)
    assert "建页" in rv.options
    assert rv.search_queries == ["无尽对决的日活怎么算"]
    assert rv.pages == ["mlbb.*"]                      # 金标 slug 作召回目标

    # 再次消费同一运行 → 已覆盖,不重复建
    again = await propose_reviews(repo=repo, store=store, project_id=project_id, run_id=run.id)
    assert again == 0
    assert len(await _open_missing_page_reviews(repo, project_id)) == 2


async def test_propose_respects_max_reviews(session_factory, project_id, repo):
    store = EvalStore(session_factory)
    run = await _seed_run(store, project_id, [
        {"question": f"缺页问题{i}", "recall_hit": False, "expected_slugs": [f"db.t{i}"]}
        for i in range(5)
    ])

    created = await propose_reviews(
        repo=repo, store=store, project_id=project_id, run_id=run.id, max_reviews=2
    )
    assert created == 2
    assert len(await _open_missing_page_reviews(repo, project_id)) == 2


async def test_missing_page_review_builds_page_via_apply(
    session_factory, project_id, repo, embedder, vectors
):
    """集成:缺页 review 走现成 apply_create_page → 目标 concept 页生成。"""
    store = EvalStore(session_factory)
    run = await _seed_run(store, project_id, [
        {"question": "关键指标口径", "recall_hit": False, "expected_slugs": ["m.kpi"]},
    ])
    await propose_reviews(repo=repo, store=store, project_id=project_id, run_id=run.id)
    review = (await _open_missing_page_reviews(repo, project_id))[0]

    before = len(await repo.list_pages(project_id, PageFilter(limit=100)))
    slug = await apply_create_page(
        repo=repo, embedder=embedder, vectors=vectors,
        project_id=project_id, review=review,
    )
    after = await repo.list_pages(project_id, PageFilter(limit=100))
    assert slug
    assert len(after) == before + 1
    built = next(p for p in after if p.slug == slug)
    assert built.type == "concept"                     # _TYPE_MAP["missing-page"]


# ── 阶段 B:弱答 ──

async def test_analyze_classifies_weak_answer(session_factory, project_id):
    """非缺页 + 低分 + 有 refs → 弱答;缺页优先;高分/无 refs/无分 不进。"""
    store = EvalStore(session_factory)
    run = await _seed_run(store, project_id, [
        {"question": "弱答", "recall_hit": True, "score": 40, "refs": ["p.a", "p.b"]},  # 弱答
        {"question": "弱答无标", "recall_hit": None, "score": 30, "refs": ["p.c"]},      # 弱答(无金标)
        {"question": "高分", "recall_hit": True, "score": 90, "refs": ["p.d"]},          # 高分 → 不进
        {"question": "低分无refs", "recall_hit": True, "score": 20, "refs": []},          # 无页可富化 → 不进
        {"question": "缺页优先", "recall_hit": False, "score": 10, "refs": ["p.e"]},      # 缺页优先于弱答
    ], )

    weak = await analyze_run(store=store, project_id=project_id, run_id=run.id, weak_score=60)
    by_q = {w.question: w for w in weak}

    assert by_q["弱答"].kind == "weak-answer"
    assert by_q["弱答"].target_slugs == ["p.a", "p.b"]   # 靶向检索到的页
    assert by_q["弱答无标"].kind == "weak-answer"
    assert "高分" not in by_q
    assert "低分无refs" not in by_q
    assert by_q["缺页优先"].kind == "missing-page"        # recall_hit False 优先归缺页


async def test_propose_creates_enrich_review_and_dedupes_per_type(
    session_factory, project_id, repo
):
    store = EvalStore(session_factory)
    run = await _seed_run(store, project_id, [
        {"question": "指标口径不清", "recall_hit": True, "score": 45, "refs": ["m.kpi"]},
    ])

    created = await propose_reviews(
        repo=repo, store=store, project_id=project_id, run_id=run.id, weak_score=60
    )
    assert created == 1
    reviews = await _open_reviews_of(repo, project_id, "enrich-page")
    assert len(reviews) == 1
    rv = reviews[0]
    assert "富化" in rv.options
    assert rv.pages == ["m.kpi"]                          # 靶向检索到的页
    assert rv.search_queries == ["指标口径不清"]

    again = await propose_reviews(
        repo=repo, store=store, project_id=project_id, run_id=run.id, weak_score=60
    )
    assert again == 0                                     # 同 (类型,问题) 去重


async def test_enrich_review_appends_section_to_existing_page(
    session_factory, project_id, repo, embedder, vectors
):
    """集成:弱答 review 走 apply_enrich_page → 现有页追加「评测反馈:待补充」段,不新建页。"""
    existing = await repo.upsert_page(Page(
        project_id=project_id, slug="m.kpi", type="metric",
        title="KPI 口径", body="# KPI 口径\n原始内容。",
    ))
    before_pages = len(await repo.list_pages(project_id, PageFilter(limit=100)))

    review = ReviewItem(
        project_id=project_id, type="enrich-page", title="指标口径不清",
        description="评测问题「指标口径不清」在本页上回答质量偏低。",
        options=["富化", "忽略"], search_queries=["指标口径不清"], pages=["m.kpi"],
    )
    slug = await apply_enrich_page(
        repo=repo, embedder=embedder, vectors=vectors,
        project_id=project_id, review=review,
    )
    assert slug == "m.kpi"
    after_pages = await repo.list_pages(project_id, PageFilter(limit=100))
    assert len(after_pages) == before_pages             # 富化不新建页
    enriched = await repo.get_page(project_id, "m.kpi")
    assert "原始内容。" in enriched.body                 # 原内容保留
    assert "评测反馈:待补充" in enriched.body            # 追加段
    assert enriched.version > existing.version           # 内容变了 → bump 版本


async def test_enrich_falls_back_to_create_when_target_missing(
    session_factory, project_id, repo, embedder, vectors
):
    """目标页不存在 → apply_enrich_page 退化为建页(缺口仍沉淀)。"""
    review = ReviewItem(
        project_id=project_id, type="enrich-page", title="不存在页的问题",
        description="...", options=["富化", "忽略"],
        search_queries=["不存在页的问题"], pages=["no.such.page"],
    )
    before = len(await repo.list_pages(project_id, PageFilter(limit=100)))
    slug = await apply_enrich_page(
        repo=repo, embedder=embedder, vectors=vectors,
        project_id=project_id, review=review,
    )
    after = await repo.list_pages(project_id, PageFilter(limit=100))
    assert slug
    assert len(after) == before + 1                      # 退化建页 → 多一页


# ── 阶段 B:弱类(跨轮历史) ──

async def test_analyze_weak_folder_needs_persistent_low_across_runs(session_factory, project_id):
    """某 folder 连续 min_runs 轮 avg 低 → 弱类,靶向该类本轮检索到的页并集。"""
    store = EvalStore(session_factory)
    # 旧运行:血缘类均分低
    await _seed_run(store, project_id, [], folder_scores={"血缘": {"avg": 40.0, "count": 3}})
    # 本轮:血缘类仍低,且该类题检索到了页(答分不低 → 不触发逐题弱答,只触发弱类)
    cur = await _seed_run(
        store, project_id,
        [{"question": "血缘题", "recall_hit": True, "score": 85,
          "refs": ["lineage.b", "lineage.a"], "folder": "血缘"}],
        folder_scores={"血缘": {"avg": 45.0, "count": 1}},
    )

    weak = await analyze_run(
        store=store, project_id=project_id, run_id=cur.id, weak_folder_score=60, min_runs=2
    )
    wf = [w for w in weak if w.kind == "weak-folder"]
    assert len(wf) == 1
    assert wf[0].folder == "血缘"
    assert wf[0].target_slugs == ["lineage.a", "lineage.b"]   # 该类涉及页并集(排序)
    # 逐题:高分且命中 → 不产 missing/weak-answer
    assert all(w.kind == "weak-folder" for w in weak)


async def test_weak_folder_not_flagged_with_insufficient_history(session_factory, project_id):
    """只有 1 轮(< min_runs)→ 不判弱类(滤单轮抖动护栏)。"""
    store = EvalStore(session_factory)
    cur = await _seed_run(
        store, project_id,
        [{"question": "血缘题", "recall_hit": True, "score": 85, "refs": ["x.a"], "folder": "血缘"}],
        folder_scores={"血缘": {"avg": 30.0, "count": 1}},
    )
    weak = await analyze_run(
        store=store, project_id=project_id, run_id=cur.id, weak_folder_score=60, min_runs=2
    )
    assert [w for w in weak if w.kind == "weak-folder"] == []
