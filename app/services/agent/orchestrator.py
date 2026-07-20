"""M0 固定链路编排:一条直线跑完,不执行、不循环。

resolve_terms → ground_tables → generate_sql → validate_sql → SqlSuggestion。
没有 LLM 自主决定下一步(那是 M2 的 tool-use 循环);这里就是普通函数编排,最可控。
"""

from __future__ import annotations

import logging
from dataclasses import asdict, dataclass, field
from uuid import UUID

from opentelemetry import trace

from app.config import get_settings
from app.domain.repository import WikiRepository
from app.infra.otel import traced
from app.infra.vectors.base import VectorStore
from app.services.agent.nl2sql import generate_sql, interpret_result, validate_sql
from app.services.agent.sql_gateway import SqlExecutor, execute_sql
from app.services.agent.tools import LlmComplete, ground_tables, resolve_terms
from app.services.embedding import EmbeddingProvider
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.types import LLMConfig

logger = logging.getLogger("biwiki.agent")


@dataclass
class SqlSuggestion:
    question: str
    rewritten_query: str
    tables: list[dict] = field(default_factory=list)   # [{slug,title,score,has_semantics}]
    sql: str = ""
    explanation: str = ""
    validation: dict = field(default_factory=dict)
    grounded: bool = False       # 是否检索到可用的表(否则不生成 SQL)
    mode: str = "chain"          # chain=M0 固定链路 | agent=ReAct 循环
    steps: list[dict] = field(default_factory=list)   # agent 模式:每步 thought/action/观察摘要
    execution: dict = field(default_factory=dict)     # M1:QueryResult.as_dict();未执行为空
    answer: str = ""             # M1:基于真实返回数字的回答;未执行为空
    skill: dict = field(default_factory=dict)         # Loop:本次加载的 Skill id/version；未使用为空

    def as_dict(self) -> dict:
        return asdict(self)


@traced("agent.suggest_sql")   # 顶层 span;下面每个 step 函数各自带 @traced,自动嵌套
async def suggest_sql(
    *,
    repo: WikiRepository,
    vectors: VectorStore,
    embedder: EmbeddingProvider,
    llm_complete: LlmComplete,
    llm_config: LLMConfig,
    prompts: PromptRegistry,
    project_id: UUID,
    question: str,
    max_tables: int,
    row_limit: int,
    executor: SqlExecutor | None = None,   # M1:传入才可能执行;否则纯 M0(只生成)
) -> SqlSuggestion:
    """接地问题 → 候选 SQL + 口径解释 + 静态校验。

    M0:executor=None,只生成不执行。
    M1:传 executor 且开 agent_execute_enabled 且校验通过 → 只读执行 → 基于真实数字解释。
    """
    span = trace.get_current_span()
    span.set_attribute("agent.question_len", len(question))
    if get_settings().otel_capture_content:
        span.set_attribute("agent.question", question[:200])
    # 日志行在请求 span 内 → 自动带 trace_id(见 _TraceIdFilter)
    logger.info("agent.suggest_sql: q=%r max_tables=%d", question[:120], max_tables)

    # ① 接地:业务名 → 库表关键词
    rewritten, _ = await resolve_terms(
        llm_complete=llm_complete, llm_config=llm_config,
        repo=repo, vectors=vectors, embedder=embedder,
        project_id=project_id, query=question,
    )
    # ② 检索相关 entity 表(带 semantic_model 的优先)
    tables = await ground_tables(
        repo=repo, vectors=vectors, embedder=embedder, project_id=project_id,
        search_query=rewritten, exact_query=question, limit=max_tables,
    )
    span.set_attribute("agent.grounded_tables", len(tables))
    tbl_meta = [
        {"slug": t.slug, "title": t.title, "score": t.score, "has_semantics": t.has_semantics}
        for t in tables
    ]
    if not tables:
        logger.info("agent.suggest_sql: 未接地任何表,不生成 SQL")
        span.set_attribute("agent.grounded", False)
        return SqlSuggestion(
            question=question, rewritten_query=rewritten, tables=[], grounded=False,
            explanation="未检索到相关的表,无法生成 SQL。可先补充/入库相关表,或换个说法。",
            validation={"ok": False, "notes": ["无接地表"]},
        )
    # ③ 生成 SQL(其内部的 llm.generate span 会挂在 generate_sql span 下)
    sql, explanation = await generate_sql(
        llm_complete=llm_complete, llm_config=llm_config, prompts=prompts,
        project_id=project_id, question=question, tables=tables, row_limit=row_limit,
        engine=get_settings().agent_sql_engine,
    )
    # ④ 静态校验(只读 / 表白名单 / LIMIT),不执行
    allowed = {t.slug for t in tables}
    v = validate_sql(sql, allowed)
    span.set_attribute("agent.grounded", True)
    span.set_attribute("agent.sql_ok", v.ok)
    logger.info(
        "agent.suggest_sql: tables=%d sql_ok=%s read_only=%s",
        len(tables), v.ok, v.read_only,
    )

    # ⑤ M1 只读执行(仅当传了 executor;execute_sql 内部再卡总开关/校验/LIMIT/超时)
    execution, answer = {}, ""
    if executor is not None:
        qr = await execute_sql(
            sql=sql, allowed_tables=allowed, executor=executor, row_limit=row_limit,
        )
        execution = qr.as_dict()
        span.set_attribute("agent.executed", qr.ok)
        if qr.ok:
            # ⑥ 基于真实返回数字解释(禁编造)
            answer = await interpret_result(
                llm_complete=llm_complete, llm_config=llm_config, prompts=prompts,
                project_id=project_id, question=question, executed_sql=qr.executed_sql,
                columns=qr.columns, rows=qr.rows, truncated=qr.truncated,
            )

    return SqlSuggestion(
        question=question, rewritten_query=rewritten, tables=tbl_meta,
        sql=sql, explanation=explanation, validation=v.as_dict(), grounded=True,
        execution=execution, answer=answer,
    )
