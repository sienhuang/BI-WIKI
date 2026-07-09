"""glossary 补库映射(enrich):代号提取 / 匹配 / body 改写 / apply 开关。"""

from __future__ import annotations

from app.domain.models import Page
from app.services.glossary.enrich import (
    _aliases_from_glossary,
    _code_from_slug,
    _match_codes,
    _rewrite_body,
    enrich_glossary_expansions,
)


# ── 纯函数单测 ──
def test_code_from_slug():
    assert _code_from_slug("metric.mlbb.active.dau", "metric") == "mlbb"
    assert _code_from_slug("ml_ods.login", "entity") == "ml_ods"
    assert _code_from_slug("gloss-wegame", "glossary") is None


def test_aliases_from_glossary():
    al = _aliases_from_glossary("Wegame", "别名/中文名:Wegame、WEGAME、Wegame2026\n说明:x")
    assert set(al) == {"Wegame", "WEGAME", "Wegame2026"}


def test_match_codes_exact_prefix_none():
    codes = {"wegame": 19, "mcgg": 29, "mlbb": 227}
    assert _match_codes(["Wegame", "WEGAME"], codes) == (["wegame"], [])   # 精确
    assert _match_codes(["mc"], codes) == ([], ["mcgg"])                    # mc 是 mcgg 前缀
    assert _match_codes(["沐瞳", "沐瞳科技"], codes) == ([], [])            # 无匹配


def test_rewrite_body_insert_and_replace():
    # 无「对应库/前缀」行 → 插到别名行后
    body = "别名/中文名:Wegame\n说明:x"
    out = _rewrite_body(body, ["wegame", "metric.wegame.*"])
    lines = out.splitlines()
    assert lines[0].startswith("别名/中文名")
    assert lines[1] == "对应库/前缀:wegame、metric.wegame.*"
    assert lines[2].startswith("说明")
    # 已有 → 替换
    out2 = _rewrite_body(out, ["mcgg"])
    assert out2.count("对应库/前缀") == 1
    assert "对应库/前缀:mcgg" in out2


# ── 集成:真实 SQLite repo ──
async def _seed(repo, project_id):
    async def mk(slug, ptype, title, body=""):
        await repo.upsert_page(Page(project_id=project_id, slug=slug, type=ptype, title=title, body=body))
    # metric 页(代号证据)
    await mk("metric.mlbb.a", "metric", "a（mlbb）")
    await mk("metric.mlbb.b", "metric", "b（mlbb）")
    await mk("metric.wegame.c", "metric", "c（wegame）")
    await mk("metric.mcgg.d", "metric", "d（mcgg）")
    await mk("metric.common.e", "metric", "e（common）")   # common 应被滤
    await mk("ml_ods.login", "entity", "login")            # entity → 代号 ml_ods
    # glossary 词条
    await mk("gloss-wegame", "glossary", "Wegame", "别名/中文名:Wegame、WEGAME\n说明:平台")
    await mk("gloss-mc", "glossary", "mc", "别名/中文名:mc")
    await mk("gloss-mt", "glossary", "沐瞳", "别名/中文名:沐瞳、沐瞳科技")


async def test_enrich_dry_run_does_not_write(repo, project_id):
    await _seed(repo, project_id)
    res = await enrich_glossary_expansions(repo=repo, project_id=project_id, apply=False)
    assert res.applied is False
    assert res.code_inventory["mlbb"] == 2 and res.code_inventory["wegame"] == 1
    assert "common" not in res.code_inventory          # 被滤
    assert "ml_ods" in res.code_inventory              # entity 代号

    by = {p.title: p for p in res.proposals}
    assert by["Wegame"].exact == ["wegame"] and by["Wegame"].expansions == ["wegame", "metric.wegame.*"]
    assert by["mc"].prefix == ["mcgg"]
    assert by["沐瞳"].expansions == []
    assert all(not p.applied for p in res.proposals)
    # dry-run 不改 body
    page = await repo.get_page(project_id, "gloss-wegame")
    assert "对应库/前缀" not in page.body


async def test_enrich_apply_writes_body(repo, project_id):
    await _seed(repo, project_id)
    res = await enrich_glossary_expansions(repo=repo, project_id=project_id, apply=True)
    assert res.applied is True
    page = await repo.get_page(project_id, "gloss-wegame")
    assert "对应库/前缀:wegame、metric.wegame.*" in page.body
    # 沐瞳 无匹配 → 不写
    mt = await repo.get_page(project_id, "gloss-mt")
    assert "对应库/前缀" not in mt.body


async def test_apply_only_selected_slugs(repo, project_id):
    """only_slugs 非 None 时只写勾选的词条,其余匹配到也不写。"""
    await _seed(repo, project_id)
    res = await enrich_glossary_expansions(
        repo=repo, project_id=project_id, apply=True, only_slugs=["gloss-wegame"]
    )
    applied = {p.slug for p in res.proposals if p.applied}
    assert applied == {"gloss-wegame"}                 # 只写了勾选的
    we = await repo.get_page(project_id, "gloss-wegame")
    mc = await repo.get_page(project_id, "gloss-mc")
    assert "对应库/前缀" in we.body                     # 勾选的写了
    assert "对应库/前缀" not in mc.body                  # mc 有匹配但未勾选 → 不写


async def test_min_evidence_filters_low_count(repo, project_id):
    await _seed(repo, project_id)
    # wegame/mcgg 各 1 个证据,min_evidence=2 时应被滤 → Wegame/mc 无匹配
    res = await enrich_glossary_expansions(repo=repo, project_id=project_id, apply=False, min_evidence=2)
    assert "wegame" not in res.code_inventory and "mlbb" in res.code_inventory
    by = {p.title: p for p in res.proposals}
    assert by["Wegame"].expansions == []
