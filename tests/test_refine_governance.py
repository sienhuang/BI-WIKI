"""知识库二次提炼 P1:治理规则扫描器(纯单测)+ RefineAgent 集成测试。"""

from __future__ import annotations

from app.domain.models import Page
from app.services.refine.agent import RefineAgent, _cluster_digest, _parse_table_comment
from app.services.refine.cluster import Item, build_clusters, semantic_clusters
from app.services.refine.governance import (
    TableInfo,
    base_db,
    run_all,
    scan_env_duplicates,
    scan_missing_comments,
    scan_orphan_tables,
    scan_unconfirmed_layer,
)


def _t(slug, db, table, layer="ODS(贴源)", weight=1.0, comment="有注释"):
    return TableInfo(slug=slug, database=db, table=table, layer=layer, weight=weight, table_comment=comment)


# ── 纯扫描器 ──
def test_base_db_strips_env_suffix():
    assert base_db("ml_ods_test") == "ml_ods"
    assert base_db("ml_ods") == "ml_ods"
    assert base_db("moba_mlbb_aliyun") == "moba_mlbb"


def test_scan_unconfirmed_layer():
    tables = [_t("a.x", "a", "x", layer="(待确认)"), _t("b.y", "b", "y", layer="ODS(贴源)"),
              _t("c.z", "c", "z", layer="")]
    gf = scan_unconfirmed_layer(tables)
    assert gf is not None and gf.count == 2 and gf.make_review
    assert set(gf.affected) == {"a.x", "c.z"}
    # 全部确认 → None
    assert scan_unconfirmed_layer([_t("b.y", "b", "y")]) is None


def test_scan_env_duplicates():
    tables = [
        _t("ml_ods.login", "ml_ods", "login"),
        _t("ml_ods_test.login", "ml_ods_test", "login"),
        _t("ml_ods_aliyun.login", "ml_ods_aliyun", "login"),
        _t("ml_ods.unique_one", "ml_ods", "unique_one"),   # 只一套环境,不算
    ]
    gf = scan_env_duplicates(tables)
    assert gf is not None and gf.count == 1               # 一组(login)跨 3 环境
    assert "ml_ods_test.login" in gf.affected and "ml_ods.unique_one" not in gf.affected


def test_scan_missing_comments():
    tables = [_t("a.x", "a", "x", comment=""), _t("b.y", "b", "y", comment="有")]
    gf = scan_missing_comments(tables)
    assert gf is not None and gf.affected == ["a.x"]


def test_scan_orphan_tables():
    tables = [_t("a.x", "a", "x"), _t("b.y", "b", "y")]
    gf = scan_orphan_tables(tables, connected_slugs={"a.x"})
    assert gf is not None and gf.affected == ["b.y"]      # b.y 不在连通集 → 孤儿
    assert scan_orphan_tables(tables, {"a.x", "b.y"}) is None


def test_parse_table_comment():
    assert _parse_table_comment("**db.t** — 榜单刷新\n\n## 基本信息") == "榜单刷新"
    assert _parse_table_comment("**db.t**\n\n## 基本信息") == ""


def test_run_all_skips_empty():
    # 全部确认分层 + 有注释 + 已连通 + 无重复 → 无 finding
    tables = [_t("a.x", "a", "x")]
    assert run_all(tables, connected_slugs={"a.x"}) == []


# ── RefineAgent 集成 ──
async def test_agent_governance_writes_findings(repo, project_id):
    # 造数据:1 待确认 + 1 环境重复对 + 1 缺注释(用待确认那张兼任)
    def mkpage(slug, layer, comment_line):
        db, tbl = slug.split(".", 1)
        return Page(
            project_id=project_id, slug=slug, type="entity", title=slug,
            body=f"**{slug}**{comment_line}\n\n## 基本信息",
            frontmatter={"database": db, "table": tbl, "layer": layer},
        )
    await repo.upsert_page(mkpage("ml_ods.login", "ODS(贴源)", " — 登录表"))
    await repo.upsert_page(mkpage("ml_ods_test.login", "ODS(贴源)", " — 登录表"))   # 与上面构成环境重复
    await repo.upsert_page(mkpage("ml_temp.scratch", "(待确认)", ""))               # 待确认 + 缺注释

    agent = RefineAgent(repo=repo)   # 不注入 vectors/embedder → 跳过索引
    res = await agent.run_governance(project_id)

    assert res.scanned == 3
    kinds = set(res.findings)
    # 至少产出:待确认分层、环境重复、缺注释三类
    assert "gov.unconfirmed_layer" in kinds
    assert "gov.env_duplicate" in kinds
    assert "gov.missing_comment" in kinds
    # finding 页确实落库且类型正确
    p = await repo.get_page(project_id, "gov.unconfirmed_layer")
    assert p is not None and p.type == "finding" and "待确认" in p.body
    # 待确认 / 环境重复会建 review
    assert res.reviews >= 2


# ── P2:聚类(语义主路)+ LLM 提炼 ──
def _it(slug, text, db="", layer="", weight=1.0):
    return Item(slug=slug, repr_text=text, db=db, layer=layer, weight=weight)


class _FakeEmbedder:
    """按代表文本里的关键词给一个可分离的假向量(同词聚一起),供聚类单测。"""
    def dim(self) -> int:
        return 3

    async def embed(self, texts):
        out = []
        for t in texts:
            out.append([1.0 if "登录" in t else 0.0, 1.0 if "充值" in t else 0.0, len(t) * 0.001])
        return out


async def test_semantic_clusters_groups_by_meaning():
    items = [_it(f"a.login{i}", "登录 表") for i in range(3)] + [_it(f"a.pay{i}", "充值 表") for i in range(3)]
    cs = await semantic_clusters(items, embedder=_FakeEmbedder(), target_size=3)
    assert sum(len(c.items) for c in cs) == 6
    # 同义项应落到同一簇:登录三条同簇、充值三条同簇
    by_slug = {it.slug: c.key for c in cs for it in c.items}
    assert by_slug["a.login0"] == by_slug["a.login1"] == by_slug["a.login2"]
    assert by_slug["a.pay0"] == by_slug["a.pay1"] != by_slug["a.login0"]


async def test_build_clusters_no_embedder_falls_back():
    # 无 embedder + 有结构 → db×layer 切分,每簇 ≤ target_size
    items = [_it(f"a.t{i}", "x", db="a", layer="ODS") for i in range(50)]
    cs = await build_clusters(items, embedder=None, target_size=10)
    assert all(len(c.items) <= 10 for c in cs) and sum(len(c.items) for c in cs) == 50


def test_cluster_digest_format():
    from app.services.refine.cluster import Cluster
    c = Cluster("c0", [_it("a.login", "登录明细 用户每日登录", db="a", layer="ODS")])
    d = _cluster_digest(c)
    assert "a / ODS" in d and "a.login" in d and "登录" in d


async def test_run_refine_with_fake_llm(repo, project_id):
    # 造若干 entity 表
    for i in range(3):
        await repo.upsert_page(Page(
            project_id=project_id, slug=f"ml_ods.tbl{i}", type="entity", title=f"ml_ods.tbl{i}",
            body=f"**ml_ods.tbl{i}** — 表{i}\n\n## 基本信息",
            frontmatter={"database": "ml_ods", "table": f"tbl{i}", "layer": "ODS(贴源)"},
        ))

    # fake LLM:产出一个 finding 块
    async def fake_llm(config, messages):
        return (
            "---FILE: wiki/findings/ml-ods-shared.md---\n"
            "---\ntype: finding\ntitle: ml_ods 共享登录前缀\n---\n"
            "ml_ods 下多张表共用登录相关前缀,建议统一治理。引用 [[ml_ods.tbl0]]。\n"
            "---END FILE---\n"
        )

    agent = RefineAgent(repo=repo, llm_complete=fake_llm, llm_config=object(), prompts=_FakePrompts())
    res = await agent.run_refine(project_id, budget_tokens=500_000)
    assert res.scanned == 3
    assert any(s for s in res.findings)
    # finding 页确实落库,类型正确
    pages = [p for p in await repo.list_pages(project_id, _all_filter()) if p.type == "finding"]
    assert any("共享登录前缀" in p.title for p in pages)


class _FakePrompts:
    async def render(self, project_id, key, vars, category="pipeline"):
        if key == "table_knowledge_user":
            return "表摘要:\n{digest}\n\n只输出 FILE 块。"
        return "你是数仓知识工程师。"


# ── 表语义建模(NL2SQL)──
def test_semantic_model_render_parse_idempotent():
    from app.services.semantic_model import apply_semantic_model, parse_semantic_model
    sm = {"grain": ["did"], "purpose": "付费设备表",
          "metrics": [{"name": "付费设备数", "expr": "count(distinct did) where is_pay=1"}],
          "aliases": {"付费设备": "is_pay"}}
    b1 = apply_semantic_model("**t** — 表\n\n## 列清单", sm)
    assert "语义模型" in b1 and "付费设备数" in b1 and "付费设备=is_pay" in b1
    # 再 apply 只替换该段、不堆叠
    b2 = apply_semantic_model(b1, {"grain": ["uid"], "purpose": "新"})
    assert b2.count("BEGIN semantic-model") == 1 and "uid" in b2 and "付费设备数" not in b2
    # None → 清除段
    assert "BEGIN semantic-model" not in apply_semantic_model(b1, None)
    # parse:从噪声里抠 JSON
    assert parse_semantic_model('好的:{"grain":["a"]} 完')["grain"] == ["a"]
    assert parse_semantic_model("没有 json") is None


def test_parse_semantic_model_tolerant():
    from app.services.semantic_model import parse_semantic_model

    # 1) markdown 围栏
    assert parse_semantic_model('```json\n{"grain": ["uid"]}\n```')["grain"] == ["uid"]
    # 2) JSONC:// 行注释 + /* 块注释 + 尾随逗号(模型照抄提示词骨架)
    jsonc = (
        '{\n'
        '  "grain": ["roleid", "time"],  // 唯一行键\n'
        '  /* 刷新方式 */\n'
        '  "refresh": "daily_incremental",\n'
        '}'
    )
    sm = parse_semantic_model(jsonc)
    assert sm["grain"] == ["roleid", "time"] and sm["refresh"] == "daily_incremental"
    # 3) 对象后还有解释性文字 → 只取对象
    assert parse_semantic_model('{"grain": ["a"]}\n\n以上就是建模结果。')["grain"] == ["a"]
    # 4) 截断(无收尾 })→ 尽力补全,已闭合字段仍可用
    truncated = '{"grain": ["roleid", "time"], "grain_desc": "单次核心事件", "refresh": "daily_incremental'
    sm = parse_semantic_model(truncated)
    assert sm is not None and sm["grain"] == ["roleid", "time"]
    # 5) 字符串里出现 // 和 , 不被误伤
    assert parse_semantic_model('{"purpose": "见 http://x , 备注"}')["purpose"] == "见 http://x , 备注"


async def test_run_modeling_writes_semantic_model(repo, project_id):
    await repo.upsert_page(Page(
        project_id=project_id, slug="msdk_ads.t", type="entity", title="msdk_ads.t",
        body="**msdk_ads.t** — 付费表\n\n## 列清单\n| did | string | 设备 |\n| is_pay | int | 付费 |",
        frontmatter={"database": "msdk_ads", "table": "t", "layer": "ADS(应用)"},
    ))
    sm_json = ('{"grain":["did"],"purpose":"付费设备表","time_column":"logymd",'
               '"columns":[{"name":"is_pay","role":"flag","biz":"是否付费","aliases":["付费设备"]}],'
               '"metrics":[{"name":"付费设备数","expr":"count(distinct did) where is_pay=1"}],'
               '"aliases":{"付费设备":"is_pay"}}')

    async def fake_llm(config, messages):
        return "好的,模型如下:\n" + sm_json

    agent = RefineAgent(repo=repo, llm_complete=fake_llm, llm_config=object(), prompts=_FakePrompts())
    res = await agent.run_modeling(project_id, budget_tokens=500_000)
    assert res.modeled == 1
    ent = await repo.get_page(project_id, "msdk_ads.t")
    assert ent.frontmatter["semantic_model"]["grain"] == ["did"]
    assert "语义模型" in ent.body and "付费设备数" in ent.body
    # 业务别名进了正文 → 搜"付费设备"能命中这张表
    res2 = await repo.keyword_search(project_id, "付费设备", limit=10)
    assert any(sp.page.slug == "msdk_ads.t" for sp in res2)


async def test_run_modeling_only_slugs_targets_subset(repo, project_id):
    """靶向:only_slugs 只建模指定 slug 的表,其余不碰、LLM 只对目标调。"""
    for i in range(3):
        await repo.upsert_page(Page(
            project_id=project_id, slug=f"ml_ods.t{i}", type="entity", title=f"ml_ods.t{i}",
            body=f"**ml_ods.t{i}** — 表{i}\n\n## 列清单\n| a | int | x |",
            frontmatter={"database": "ml_ods", "table": f"t{i}", "layer": "ODS(贴源)"},
        ))
    seen: list = []

    async def fake_llm(config, messages):
        seen.append(messages[-1].content)
        return '{"grain":["a"],"purpose":"x","columns":[],"metrics":[],"aliases":{}}'

    agent = RefineAgent(repo=repo, llm_complete=fake_llm, llm_config=object(), prompts=_FakePrompts())
    res = await agent.run_modeling(project_id, budget_tokens=500_000, only_slugs={"ml_ods.t1"})

    assert res.modeled == 1 and len(seen) == 1          # 只建了目标那张
    assert "ml_ods.t1" in seen[0]                        # 喂给 LLM 的正是目标表
    assert (await repo.get_page(project_id, "ml_ods.t1")).frontmatter.get("semantic_model")
    assert not (await repo.get_page(project_id, "ml_ods.t0")).frontmatter.get("semantic_model")
    assert not (await repo.get_page(project_id, "ml_ods.t2")).frontmatter.get("semantic_model")


async def test_run_refine_concurrent_respects_budget(repo, project_id):
    # 6 张表 → 多个簇;并发分批跑,预算极小 → 跑一批就停(不会把所有簇都调一遍)
    for i in range(6):
        await repo.upsert_page(Page(
            project_id=project_id, slug=f"ml_ods.t{i}", type="entity", title=f"ml_ods.t{i}",
            body=f"**ml_ods.t{i}** — 表{i}\n\n## 基本信息",
            frontmatter={"database": "ml_ods", "table": f"t{i}", "layer": "ODS(贴源)"},
        ))
    calls = {"n": 0}

    async def fake_llm(config, messages):
        calls["n"] += 1
        return "x" * 9000   # ≈3000 tokens/簇

    agent = RefineAgent(repo=repo, llm_complete=fake_llm, llm_config=object(),
                        prompts=_FakePrompts(), embedder=_FakeEmbedder())
    res = await agent.run_refine(project_id, budget_tokens=2000, concurrency=2, max_per_cluster=2)
    assert res.scanned == 6
    # 第一批(2 簇 ≈6000 token)就超 2000 预算 → 停;不会把全部 3 簇都调
    assert 1 <= calls["n"] <= 2


def _all_filter():
    from app.domain.repository import PageFilter
    return PageFilter(type="finding", limit=500)


# ── 模式 2:洞察回写 entity ──
def test_apply_insights_idempotent():
    from app.services.page_insights import INSIGHT_HEADING, apply_insights
    ins = [{"from": "gov.x", "point": "MLBB DAU 口径"}]
    b1 = apply_insights("**t** — 表\n\n## 基本信息\n…", ins)
    assert INSIGHT_HEADING in b1 and "gov.x" in b1 and "DAU" in b1
    # 再 apply(可能换内容)只替换该段,不重复堆叠
    b2 = apply_insights(b1, [{"from": "gov.y", "point": "新洞察"}])
    assert b2.count(INSIGHT_HEADING) == 1 and "gov.x" not in b2 and "gov.y" in b2
    # 空 insights → 清除该段
    assert INSIGHT_HEADING not in apply_insights(b1, [])


async def test_backfeed_writes_insight_into_entity(repo, project_id):
    # entity + 引用它的 finding(标题带业务词)
    await repo.upsert_page(Page(
        project_id=project_id, slug="ml_ods.gameserver_login", type="entity",
        title="ml_ods.gameserver_login", body="**ml_ods.gameserver_login** — 登陆游戏\n\n## 基本信息",
        frontmatter={"database": "ml_ods", "table": "gameserver_login", "layer": "ODS(贴源)"},
    ))
    fnd = await repo.upsert_page(Page(
        project_id=project_id, slug="gov.mlbb_dau_source", type="finding",
        title="MLBB DAU 计算来源",
        body="# MLBB DAU 计算来源\n\nMLBB 的日活 DAU 来源表是 [[ml_ods.gameserver_login]],按 uid 去重即得日活。",
    ))
    await repo.set_page_edges(project_id, fnd.id, ["ml_ods.gameserver_login"])

    agent = RefineAgent(repo=repo)
    n = await agent._backfeed(project_id, ["gov.mlbb_dau_source"])
    assert n == 1
    ent = await repo.get_page(project_id, "ml_ods.gameserver_login")
    # 表页正文现在含:标题业务词 + **关于本表的实际洞察摘录** + 溯源链接
    assert "相关洞察" in ent.body and "DAU" in ent.body and "[[gov.mlbb_dau_source]]" in ent.body
    assert "按 uid 去重即得日活" in ent.body and "本表" in ent.body   # 摘录到了讲本表的那句
    ins = ent.frontmatter["derived_insights"][0]
    assert ins["from"] == "gov.mlbb_dau_source" and ins["title"] == "MLBB DAU 计算来源"
    assert "uid 去重" in ins["point"]
    # 现在搜 "dau" / "去重" 都能命中这张表(回写前不能)
    res = await repo.keyword_search(project_id, "dau", limit=10)
    assert any(sp.page.slug == "ml_ods.gameserver_login" for sp in res)
