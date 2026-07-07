"""两步 ingest 管线测试:用 fake LLM 跑通 source → 生成页入库,不烧 token。"""

from __future__ import annotations

from uuid import uuid4

import pytest
import pytest_asyncio

from app.domain.models import Source
from app.domain.repository import PageFilter
from app.services.ingest.pipeline import ingest_source
from app.services.llm.types import LLMConfig

GENERATION = """---FILE: wiki/sources/paper.md---
---
type: source
title: 论文摘要
---
这是来源摘要。
---END FILE---

---FILE: wiki/entities/openai.md---
---
type: entity
title: OpenAI
---
做 AI 的公司。
---END FILE---

---REVIEW: suggestion | 可深挖---
建议进一步研究。
OPTIONS: Create Page | Skip
---END REVIEW---
"""


class FakeLLM:
    """按调用顺序返回预设响应:第 1 次=分析,第 2 次=生成。"""

    def __init__(self, responses: list[str]):
        self.responses = responses
        self.calls = 0

    async def __call__(self, config, messages) -> str:
        idx = self.calls
        self.calls += 1
        return self.responses[idx]


@pytest_asyncio.fixture
async def source(repo, store, project_id) -> Source:
    key = f"{project_id}/hash/note.txt"
    await store.put(key, "一篇关于 OpenAI 的文章".encode())
    return await repo.create_source(
        Source(project_id=project_id, filename="note.txt", object_key=key, hash="hash")
    )


async def test_ingest_creates_pages(repo, store, project_id, source):
    fake = FakeLLM(["[分析结果]", GENERATION])
    result = await ingest_source(
        repo=repo,
        store=store,
        llm_config=LLMConfig(),
        project_id=project_id,
        source_id=source.id,
        llm_complete=fake,
    )

    assert fake.calls == 2  # 两步各调一次
    assert result.page_count == 2
    assert set(result.written_slugs) == {"paper", "openai"}
    assert result.review_count == 1

    # 页确实进了库,且 sources 字段回填了源文件名
    page = await repo.get_page(project_id, "openai")
    assert page is not None
    assert page.type == "entity"
    assert "note.txt" in page.frontmatter["sources"]

    all_pages = await repo.list_pages(project_id, PageFilter())
    assert len(all_pages) == 2

    # 审阅项也落库了(内容:type/title/options/搜索词)
    reviews = await repo.list_reviews(project_id)
    assert len(reviews) == 1
    rv = reviews[0]
    assert rv.type == "suggestion"
    assert "Create Page" in rv.options
    assert rv.source_id == source.id  # 可溯源到本次 ingest 的 source


_TABLES_JSON = """[
  {"databaseName": "ml_ods_dev", "tableName": "t_one", "fullTableName": "ml_ods_dev.t_one",
   "tableType": "external_table", "columnCount": 2, "partitionKeys": ["logymd"],
   "columns": [
     {"name": "roleid", "type": "decimal(20,0)", "position": 1, "is_nullable": true, "is_partition_key": false},
     {"name": "logymd", "type": "string", "position": 1, "is_nullable": true, "is_partition_key": true}],
   "metadata": {"guid": "g1", "location": "s3a://x/t_one", "latestPartition": "logymd=2026-06-11",
                "partition_row_count": 4}},
  {"databaseName": "ml_ods_dev", "tableName": "t_two", "fullTableName": "ml_ods_dev.t_two",
   "tableType": "external_table", "columnCount": 1,
   "columns": [{"name": "ts", "type": "timestamp", "position": 1, "is_nullable": true}],
   "metadata": {"guid": "g2", "location": "s3a://x/t_two"}}
]"""


@pytest_asyncio.fixture
async def table_source(repo, store, project_id) -> Source:
    key = f"{project_id}/hash/tables_page_0001.md"
    await store.put(key, _TABLES_JSON.encode())
    return await repo.create_source(
        Source(project_id=project_id, filename="tables_page_0001.md", object_key=key, hash="h2")
    )


async def test_ingest_table_json_deterministic(repo, store, project_id, table_source):
    """表 JSON 走确定性渲染:每表一页、全列保留、不截断;富化追加业务小节。"""
    # max_source_chars=10 远小于输入:若误走截断路径会丢数据。表路径必须无视它。
    enrich = FakeLLM(["业务含义:测试表。"] * 10)
    result = await ingest_source(
        repo=repo,
        store=store,
        llm_config=LLMConfig(),
        project_id=project_id,
        source_id=table_source.id,
        llm_complete=enrich,
        max_source_chars=10,
        enrich_tables=True,
        extract_knowledge=False,  # 本用例只验证确定性渲染 + 逐表富化
    )

    assert result.page_count == 2
    assert set(result.written_slugs) == {"ml_ods_dev.t_one", "ml_ods_dev.t_two"}
    assert result.review_count == 0
    assert enrich.calls == 2  # 每表富化一次

    p1 = await repo.get_page(project_id, "ml_ods_dev.t_one")
    assert p1 is not None and p1.type == "entity"
    # 全部列与关键元数据都在正文(无损)
    assert "`roleid`" in p1.body and "`logymd`" in p1.body
    assert "decimal(20,0)" in p1.body
    assert "s3a://x/t_one" in p1.body and "g1" in p1.body
    assert "logymd=2026-06-11" in p1.body
    # 富化小节被追加
    assert "业务理解(AI 补充)" in p1.body and "业务含义:测试表。" in p1.body
    # 结构化事实进了 frontmatter,便于检索/血缘
    assert p1.frontmatter.get("database") == "ml_ods_dev"
    assert p1.frontmatter.get("guid") == "g1"


async def test_ingest_table_json_no_enrich(repo, store, project_id, table_source):
    """关掉富化与知识抽取:不调用 LLM,仍输出完整事实页。"""
    never = FakeLLM([])
    result = await ingest_source(
        repo=repo, store=store, llm_config=LLMConfig(), project_id=project_id,
        source_id=table_source.id, llm_complete=never,
        enrich_tables=False, extract_knowledge=False,
    )
    assert result.page_count == 2
    assert never.calls == 0
    assert result.llm_chars == 0
    p1 = await repo.get_page(project_id, "ml_ods_dev.t_one")
    assert "`roleid`" in p1.body


async def test_ingest_table_json_extracts_knowledge(repo, store, project_id, table_source):
    """表 JSON 除生成 entity 外,还能从一批表识别出 concept/finding 等知识页。"""
    concept_block = (
        "---FILE: wiki/concepts/拍卖行交易.md---\n"
        "---\n"
        "type: concept\n"
        "title: 拍卖行交易\n"
        'sources: ["tables_page_0001.md"]\n'
        "---\n"
        "拍卖行交易域,涉及 [[ml_ods_dev.t_one]] 与 [[ml_ods_dev.t_two]]。\n"
        "---END FILE---\n"
    )
    llm = FakeLLM([concept_block])  # 关掉逐表富化,唯一一次 LLM 调用就是知识抽取
    result = await ingest_source(
        repo=repo, store=store, llm_config=LLMConfig(), project_id=project_id,
        source_id=table_source.id, llm_complete=llm,
        enrich_tables=False, extract_knowledge=True,
    )
    # 2 张表 entity + 1 个 concept
    assert result.page_count == 3
    types = {p.type for p in result.written_pages}
    assert "entity" in types and "concept" in types
    page = await repo.get_page(project_id, "拍卖行交易")
    assert page is not None and page.type == "concept"
    assert "[[ml_ods_dev.t_one]]" in page.body


async def test_ingest_missing_source_raises(repo, store, project_id):
    fake = FakeLLM(["x", "y"])
    with pytest.raises(ValueError, match="source not found"):
        await ingest_source(
            repo=repo,
            store=store,
            llm_config=LLMConfig(),
            project_id=project_id,
            source_id=uuid4(),
            llm_complete=fake,
        )
