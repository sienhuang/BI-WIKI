"""文本式 ReAct 循环(agent 模式)。

当前 LLM 走 CLI/OpenAI 兼容端点、**不支持 native tool-use**(见 docs/bi-agent-design.md §3 前置必查),
故用**文本协议**驱动:每轮让 LLM 输出一个 JSON 动作,我们执行工具、把观察喂回,直到它 finalize。

工具(M0 范围,**不执行 SQL**):
  - search_tables{query}      → 检索候选表(slug + 是否有语义)
  - get_table_semantics{slug} → 取某表的列/口径/grain(agent 决定看哪些)
  - validate_sql{sql}         → 静态校验(只读/表白名单/LIMIT),供 agent 自我纠错
  - finalize{sql, explanation}→ 结束,产出候选 SQL

护栏:max_steps 上限;finalize 的 SQL 无论如何再过一遍 validate 作为终校验(白名单=agent 见过的表)。
"""

from __future__ import annotations

import json
import logging
import re
from uuid import UUID

from opentelemetry import trace

from app.config import get_settings
from app.domain.repository import WikiRepository
from app.infra.otel import traced
from app.infra.vectors.base import VectorStore
from app.services.agent.nl2sql import interpret_result, validate_sql
from app.services.agent.orchestrator import SqlSuggestion
from app.services.agent.skills.models import AgentSkill
from app.services.agent.sql_gateway import SqlExecutor, execute_sql
from app.services.agent.tools import (
    GroundedTable,
    LlmComplete,
    get_table_semantics,
    ground_tables,
    resolve_terms,
)
from app.services.embedding import EmbeddingProvider
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.types import ChatMessage, LLMConfig, Role

logger = logging.getLogger("biwiki.agent")


def _parse_action(raw: str) -> dict | None:
    """从 LLM 输出里抠出 JSON 动作(容忍围栏/前后杂字)。失败返回 None。"""
    s = (raw or "").strip()
    s = re.sub(r"^```(?:json)?\s*|\s*```$", "", s, flags=re.MULTILINE).strip()
    a, b = s.find("{"), s.rfind("}")
    if a == -1 or b <= a:
        return None
    try:
        d = json.loads(s[a : b + 1])
    except (json.JSONDecodeError, ValueError):
        return None
    return d if isinstance(d, dict) and d.get("action") else None


def _obs(payload: dict) -> str:
    return "Observation: " + json.dumps(payload, ensure_ascii=False)


@traced("agent.run_loop")
async def run_agent_loop(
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
    max_steps: int,
    executor: SqlExecutor | None = None,   # 传了且开总闸 → agent 可用 run_sql 真跑
    max_sql_runs: int = 3,
    skill: AgentSkill | None = None,
    skill_selection: str = "none",
) -> SqlSuggestion:
    """跑 ReAct 循环。executor=None(或总闸关)→ 只出候选 SQL;否则 agent 可 run_sql 真跑并自纠错。"""
    span = trace.get_current_span()
    logger.info("agent.run_loop: q=%r max_steps=%d", question[:120], max_steps)

    known: dict[str, GroundedTable] = {}   # agent 见过的表(slug→表);终校验白名单来自这里
    steps: list[dict] = []
    # 允许真跑 = 传了 executor 且后端总闸开(前端「自动执行」由 executor 是否传入体现)
    allow_exec = executor is not None and get_settings().agent_execute_enabled
    sql_runs = 0
    last_exec = None   # 最近一次**成功**的执行结果(QueryResult),供 finalize 后解释
    last_run = None    # 最近一次执行(成功或失败),用于把失败也浮到顶部(如 403 权限)
    span.set_attribute("agent.allow_exec", allow_exec)
    span.set_attribute("agent.skill_id", skill.id if skill else "")
    span.set_attribute("agent.skill_version", skill.version if skill else 0)

    sys_prompt = await prompts.render(
        project_id, "react",
        {"row_limit": row_limit, "engine": get_settings().agent_sql_engine, "execute": allow_exec},
        "agent",
    )
    if skill is not None:
        sys_prompt += skill.prompt_block()
    messages: list[ChatMessage] = [
        ChatMessage(role=Role.system, content=sys_prompt),
        ChatMessage(role=Role.user, content=f"分析问题:{question}"),
    ]

    final_sql, final_expl = "", ""
    for i in range(max(1, max_steps)):
        raw = await llm_complete(llm_config, messages)
        messages.append(ChatMessage(role=Role.assistant, content=raw))
        act = _parse_action(raw)
        if act is None:
            # 格式坏了:提示一次,让它重出;连续坏则靠 max_steps 兜底
            messages.append(ChatMessage(role=Role.user, content=_obs(
                {"error": "无法解析,请只输出一个 JSON:{thought, action, action_input}"})))
            steps.append({"step": i + 1, "action": "(parse_error)", "raw": raw[:200]})
            continue

        name = str(act.get("action") or "")
        ainput = act.get("action_input") or {}
        thought = str(act.get("thought") or "")
        step_rec = {"step": i + 1, "thought": thought, "action": name, "action_input": ainput}

        if skill is not None and skill.allowed_actions and name not in skill.allowed_actions:
            obs = {"error": f"当前 Skill 不允许动作:{name}"}
            step_rec["observation"] = "Skill 动作约束拒绝"
            messages.append(ChatMessage(role=Role.user, content=_obs(obs)))
            steps.append(step_rec)
            continue

        if name == "finalize":
            final_sql = str(ainput.get("sql") or "").strip()
            final_expl = str(ainput.get("explanation") or "").strip()
            step_rec["observation"] = "(finalize)"
            steps.append(step_rec)
            break

        # ── 分派工具 ──
        if name == "search_tables":
            q = str(ainput.get("query") or question)
            rewritten, _ = await resolve_terms(
                llm_complete=llm_complete, llm_config=llm_config,
                repo=repo, vectors=vectors, embedder=embedder, project_id=project_id, query=q,
            )
            tables = await ground_tables(
                repo=repo, vectors=vectors, embedder=embedder, project_id=project_id,
                search_query=rewritten, exact_query=q, limit=max_tables,
            )
            obs = {"tables": [
                {"slug": t.slug, "title": t.title, "has_semantics": t.has_semantics}
                for t in tables
            ]}
            step_rec["observation"] = f"{len(tables)} 张候选表"
        elif name == "get_table_semantics":
            slug = str(ainput.get("slug") or "")
            t = await get_table_semantics(repo=repo, project_id=project_id, slug=slug)
            if t is None:
                obs = {"error": f"表 {slug} 不存在或非 entity"}
                step_rec["observation"] = "表不存在"
            else:
                known[t.slug] = t
                obs = {"slug": t.slug, "columns": t.columns, "semantics": t.semantic_md[:1200]}
                step_rec["observation"] = f"取得 {t.slug} 语义"
        elif name == "validate_sql":
            sql = str(ainput.get("sql") or "")
            v = validate_sql(sql, set(known.keys()))
            obs = v.as_dict()
            step_rec["observation"] = f"ok={v.ok} 未知表={v.unknown_tables}"
        elif name == "run_sql":
            sql = str(ainput.get("sql") or "")
            if not allow_exec:
                obs = {"error": "执行未开启,请直接 finalize 出候选 SQL(不执行)"}
                step_rec["observation"] = "执行未开启"
            elif sql_runs >= max(1, max_sql_runs):
                obs = {"error": f"已达执行次数上限 {max_sql_runs},请基于已有结果 finalize"}
                step_rec["observation"] = "达执行上限"
            else:
                sql_runs += 1
                qr = await execute_sql(
                    sql=sql, allowed_tables=set(known.keys()), executor=executor,
                    row_limit=row_limit,
                )
                last_run = qr
                if qr.ok:
                    last_exec = qr
                    # 回喂列名 + 前几行,让 agent 判断结果是否合理(控 token,只给样本)
                    obs = {"ok": True, "columns": qr.columns, "sample_rows": qr.rows[:5],
                           "row_count": qr.row_count, "truncated": qr.truncated}
                    step_rec["observation"] = f"跑通 {qr.row_count} 行"
                else:
                    obs = {"ok": False, "error": qr.error}   # 报错回喂 → agent 自纠错
                    step_rec["observation"] = f"执行失败:{qr.error[:60]}"
        else:
            tools = "search_tables/get_table_semantics/validate_sql/" + ("run_sql/" if allow_exec else "") + "finalize"
            obs = {"error": f"未知 action:{name}(可用:{tools})"}
            step_rec["observation"] = "未知 action"

        messages.append(ChatMessage(role=Role.user, content=_obs(obs)))
        steps.append(step_rec)
    else:
        logger.info("agent.run_loop: 达到 max_steps 仍未 finalize")

    # 终校验:白名单 = agent 实际看过语义的表
    allowed = set(known.keys())
    v = validate_sql(final_sql, allowed) if final_sql else None
    tbl_meta = [
        {"slug": t.slug, "title": t.title, "score": t.score, "has_semantics": t.has_semantics}
        for t in known.values()
    ]

    # 有成功执行过 → 基于**真实返回数字**解释(禁编造);answer 是循环执行的落点。
    # 没成功但跑过(如 403 权限失败)→ 把最后一次失败结果也浮到顶部,免得错误只藏在步骤里。
    execution, answer = {}, ""
    if last_exec is not None:
        execution = last_exec.as_dict()
        answer = await interpret_result(
            llm_complete=llm_complete, llm_config=llm_config, prompts=prompts,
            project_id=project_id, question=question, executed_sql=last_exec.executed_sql,
            columns=last_exec.columns, rows=last_exec.rows, truncated=last_exec.truncated,
        )
    elif last_run is not None:
        execution = last_run.as_dict()   # 失败的执行(error 里有 403 等原因)

    span.set_attribute("agent.steps", len(steps))
    span.set_attribute("agent.sql_ok", bool(v and v.ok))
    span.set_attribute("agent.sql_runs", sql_runs)
    span.set_attribute("agent.executed", bool(last_exec))
    logger.info("agent.run_loop: steps=%d sql_ok=%s sql_runs=%d executed=%s",
                len(steps), bool(v and v.ok), sql_runs, bool(last_exec))

    return SqlSuggestion(
        question=question, rewritten_query="", tables=tbl_meta,
        sql=final_sql, explanation=final_expl or ("(达到最大步数未产出 SQL)" if not final_sql else ""),
        validation=(v.as_dict() if v else {"ok": False, "notes": ["未产出 SQL"]}),
        grounded=bool(known), mode="agent", steps=steps,
        execution=execution, answer=answer,
        skill=(
            {
                **skill.as_dict(),
                "matched": True,
                "selection": skill_selection,
                "reason": "auto_matched" if skill_selection == "auto" else "explicit",
            }
            if skill else {
                "matched": False,
                "selection": skill_selection,
                "reason": "disabled" if skill_selection in {"", "none"} else "no_match",
            }
        ),
    )
