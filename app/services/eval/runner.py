"""评估编排:跑全套评测集 → 回答 → 裁判打分 → 落库聚合。

run_evaluation:核心循环(纯函数式,便于用 mock 测)。
EvalRunner:异步任务包装(仿 IngestJobRunner),手动触发 / 定时器都用它,fire-and-forget。
"""

from __future__ import annotations

import asyncio
import logging
from fnmatch import fnmatch
from typing import Awaitable, Callable
from uuid import UUID

from app.config import get_settings
from app.infra.vectors.base import VectorStore
from app.services.agent.loop import run_agent_loop
from app.services.agent.orchestrator import SqlSuggestion, suggest_sql
from app.services.agent.sql_gateway import mtbi_cli_executor
from app.services.agent.skills import get_skill_registry
from app.services.chat import answer_once
from app.services.embedding import EmbeddingProvider
from app.services.eval.judge import judge_answer, judge_recall
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.eval.models import EvalItem, EvalResult, EvalRun
from app.services.eval.store import EvalStore
from app.services.llm.client import complete as default_complete
from app.services.llm.client import config_from_settings
from app.services.llm.types import ChatMessage, LLMConfig

logger = logging.getLogger("biwiki.eval")

LlmComplete = Callable[[LLMConfig, list[ChatMessage]], Awaitable[str]]
ProgressCb = Callable[[int, int], Awaitable[None]] | None


def _agent_answer(suggestion: SqlSuggestion) -> str:
    """把结构化 Agent 结果整理成可供现有裁判阅读的回答。"""
    parts: list[str] = []
    if suggestion.answer:
        parts.append(suggestion.answer)
    elif suggestion.explanation:
        parts.append(suggestion.explanation)
    if suggestion.sql:
        parts.append(f"SQL:\n```sql\n{suggestion.sql}\n```")
    if suggestion.validation:
        parts.append(f"SQL 校验:{'通过' if suggestion.validation.get('ok') else '未通过'}")
    execution = suggestion.execution or {}
    if execution.get("error"):
        parts.append(f"执行:{execution['error']}")
    elif execution.get("ok") and not suggestion.answer:
        parts.append(
            f"执行成功，返回 {execution.get('row_count', 0)} 行；"
            f"结果预览:{(execution.get('rows') or [])[:5]}"
        )
    return "\n\n".join(parts) or "Agent 未生成可用回答。"


def _agent_details(suggestion: SqlSuggestion) -> dict:
    """持久化可诊断信息；结果行仅留预览，避免 EvalResult JSON 无限膨胀。"""
    details = suggestion.as_dict()
    execution = dict(details.get("execution") or {})
    rows = list(execution.get("rows") or [])
    if len(rows) > 20:
        execution["rows"] = rows[:20]
        execution["preview_truncated"] = True
    details["execution"] = execution
    return details


def _result_mapping(execution: dict) -> dict[str, str]:
    columns = [str(c) for c in execution.get("columns") or []]
    rows = execution.get("rows") or []
    if not rows:
        return {}
    return {name: str(value) for name, value in zip(columns, rows[0], strict=False)}


def _agent_metrics(item: EvalItem, suggestion: SqlSuggestion, *, max_steps: int) -> dict:
    """Agent 不用统一 LLM 印象分；按选表、SQL、执行结果和循环能力确定性验收。"""
    criteria = item.criteria or {}
    sql_lower = (suggestion.sql or "").lower()
    table_slugs = [str(t.get("slug", "")) for t in suggestion.tables]
    checks: dict[str, bool] = {
        "grounded": bool(suggestion.grounded),
        "generated_sql": bool((suggestion.sql or "").strip()),
        "validation_ok": bool(suggestion.validation.get("ok")),
    }
    if item.expected_slugs:
        checks["table_hit"] = all(
            any(fnmatch(slug, pattern) for slug in table_slugs)
            for pattern in item.expected_slugs
        )
    required = [str(v).strip().lower() for v in criteria.get("required_sql_terms", []) if str(v).strip()]
    forbidden = [str(v).strip().lower() for v in criteria.get("forbidden_sql_terms", []) if str(v).strip()]
    if required:
        checks["required_sql"] = all(term in sql_lower for term in required)
    if forbidden:
        checks["forbidden_sql"] = not any(term in sql_lower for term in forbidden)

    execution = suggestion.execution or {}
    expected_result = criteria.get("expected_result") or {}
    if item.agent_execute or expected_result:
        checks["execution_ok"] = bool(execution.get("ok"))
    if expected_result:
        actual = _result_mapping(execution)
        checks["result_match"] = all(
            actual.get(str(column)) == str(value)
            for column, value in expected_result.items()
        )

    if item.target == "agent_loop":
        steps = suggestion.steps or []
        actions = [str(step.get("action", "")) for step in steps]
        checks["finalized"] = "finalize" in actions and bool(suggestion.sql)
        checks["within_step_budget"] = len(steps) <= max(1, max_steps)
        expected_actions = [str(v) for v in criteria.get("expected_actions", []) if str(v)]
        if expected_actions:
            checks["expected_actions"] = all(action in actions for action in expected_actions)
        if criteria.get("require_correction"):
            had_failure = any(
                step.get("action") == "run_sql"
                and str(step.get("observation", "")).startswith("执行失败")
                for step in steps
            )
            checks["self_correction"] = had_failure and bool(execution.get("ok"))
        expected_skill = str(criteria.get("expected_skill") or "").strip()
        if expected_skill:
            checks["skill_match"] = suggestion.skill.get("id") == expected_skill

    failed = [name for name, ok in checks.items() if not ok]
    score = round(100 * sum(checks.values()) / len(checks), 2) if checks else 0.0
    return {
        "kind": item.target,
        "checks": checks,
        "passed": not failed,
        "score": score,
        "failed": failed,
    }


async def run_evaluation(
    *,
    store: EvalStore,
    repo,
    vectors: VectorStore,
    embedder: EmbeddingProvider,
    llm_config: LLMConfig,
    project_id: UUID,
    run_id: UUID,
    items: list[EvalItem],
    llm_complete: LlmComplete = default_complete,
    on_progress: ProgressCb = None,
) -> float | None:
    """对 items 逐题回答+打分,逐条落库,最后聚合 avg 写回 run。返回 avg_score。"""
    await store.update_run(run_id, status="running")
    prompts = PromptRegistry(repo)   # 裁判 prompt 走 DB(category='eval'),可在线改
    settings = get_settings()
    scores: list[float] = []
    recalls: list[bool] = []                  # 有金标的题:是否命中(hit@k)
    by_folder: dict[str, list[float]] = {}    # 文件夹名 → 分数列表
    recall_by_folder: dict[str, list[bool]] = {}
    capability_by_target: dict[str, list[dict]] = {}
    total = len(items)
    for i, it in enumerate(items, 1):
        details: dict = {}
        metrics: dict = {}
        # 1) 按题目目标走线上同款问答或 Agent 固定链路(不落库聊天消息)
        try:
            if it.target in {"agent_chain", "agent_loop"}:
                common = {
                    "repo": repo,
                    "vectors": vectors,
                    "embedder": embedder,
                    "llm_complete": llm_complete,
                    "llm_config": llm_config,
                    "prompts": prompts,
                    "project_id": project_id,
                    "question": it.question,
                    "max_tables": settings.agent_max_tables,
                    "row_limit": settings.agent_sql_row_limit,
                    "executor": mtbi_cli_executor if it.agent_execute else None,
                }
                if it.target == "agent_loop":
                    skill_selection = str(it.criteria.get("skill_id") or "auto")
                    skill = get_skill_registry().resolve(
                        skill_selection, it.question,
                    )
                    suggestion = await run_agent_loop(
                        **common,
                        max_steps=settings.agent_max_steps,
                        max_sql_runs=settings.agent_max_sql_runs,
                        skill=skill,
                        skill_selection=skill_selection,
                    )
                else:
                    suggestion = await suggest_sql(**common)
                answer = _agent_answer(suggestion)
                details = _agent_details(suggestion)
                metrics = _agent_metrics(it, suggestion, max_steps=settings.agent_max_steps)
                refs = [
                    {
                        "slug": table.get("slug", ""),
                        "title": table.get("title", ""),
                        "type": "entity",
                        "score": table.get("score", 0),
                    }
                    for table in suggestion.tables
                ]
            else:
                answer, refs = await answer_once(
                    repo=repo, vectors=vectors, embedder=embedder, llm_config=llm_config,
                    project_id=project_id, query=it.question, llm_complete=llm_complete,
                )
        except Exception as e:  # noqa: BLE001 - 单题失败不该中断整轮
            answer, refs = "", []
            score, reason = None, f"回答失败:{e}"
            metrics = {
                "kind": it.target,
                "checks": {"completed": False},
                "passed": False,
                "score": 0.0,
                "failed": ["completed"],
            }
        else:
            # 2) Chat 评回答质量；Agent 主分来自确定性能力检查，参考答案只追加回答质量检查。
            if it.target == "chat":
                score, reason = await judge_answer(
                    llm_complete, llm_config,
                    question=it.question, answer=answer,
                    reference=it.reference_answer, refs=refs,
                    prompts=prompts, project_id=project_id,
                )
            else:
                reason = "；".join(metrics.get("failed", [])) or "Agent 能力检查通过"
                if it.reference_answer:
                    answer_score, answer_reason = await judge_answer(
                        llm_complete, llm_config,
                        question=it.question, answer=answer,
                        reference=it.reference_answer, refs=refs,
                        prompts=prompts, project_id=project_id,
                    )
                    min_score = float(it.criteria.get("answer_min_score", 70))
                    answer_ok = answer_score is not None and answer_score >= min_score
                    metrics["checks"]["answer_quality"] = answer_ok
                    metrics["answer_score"] = answer_score
                    metrics["answer_reason"] = answer_reason
                    if not answer_ok:
                        metrics["failed"].append("answer_quality")
                        metrics["passed"] = False
                    checks = metrics["checks"]
                    metrics["score"] = round(100 * sum(checks.values()) / len(checks), 2)
                    reason = "；".join(metrics["failed"]) or answer_reason or "Agent 能力检查通过"
                score = float(metrics["score"])
        # 3) 召回判定:通配符(glob)命中 或 自然语言(LLM)满足。无标准 → None,不计。
        recall_hit = await judge_recall(
            llm_complete, llm_config,
            expected_slugs=it.expected_slugs, recall_goal=it.recall_goal, refs=refs,
            prompts=prompts, project_id=project_id,
        )
        if it.target == "chat":
            checks = {"answer_quality": score is not None and score >= settings.eval_feedback_weak_score}
            if recall_hit is not None:
                checks["recall_hit"] = recall_hit
            metrics = {
                "kind": "chat", "checks": checks, "passed": all(checks.values()),
                "score": score, "failed": [name for name, ok in checks.items() if not ok],
            }
        elif recall_hit is not None:
            metrics["recall_hit"] = recall_hit
        await store.add_result(EvalResult(
            run_id=run_id, item_id=it.id, question=it.question, folder=it.folder_name,
            target=it.target,
            reference_answer=it.reference_answer, answer=answer,
            score=score, recall_hit=recall_hit, reason=reason, refs=refs, details=details,
            metrics=metrics,
        ))
        capability_by_target.setdefault(it.target, []).append(metrics)
        fname = it.folder_name or "默认"
        if score is not None and it.target == "chat":
            scores.append(score)
            # avg/folder_scores 是既有 Chat 裁判信号；Agent 分数口径不同，不能混入。
            by_folder.setdefault(fname, []).append(score)
        if recall_hit is not None and it.target == "chat":
            recalls.append(recall_hit)
            recall_by_folder.setdefault(fname, []).append(recall_hit)
        if on_progress is not None:
            await on_progress(i, total)
    avg = round(sum(scores) / len(scores), 2) if scores else None
    recall_rate = round(sum(recalls) / len(recalls), 4) if recalls else None
    folder_scores: dict[str, dict] = {
        name: {"avg": round(sum(v) / len(v), 2), "count": len(v)} for name, v in by_folder.items()
    }
    # 把召回率并进各文件夹明细(可能有的文件夹只有金标、没成功打分,反之亦然)
    for name, v in recall_by_folder.items():
        folder_scores.setdefault(name, {})
        folder_scores[name]["recall"] = round(sum(v) / len(v), 4)
        folder_scores[name]["recall_count"] = len(v)
    capability_scores: dict[str, dict] = {}
    for target, values in capability_by_target.items():
        check_names = sorted({name for value in values for name in value.get("checks", {})})
        capability_scores[target] = {
            "count": len(values),
            "pass_rate": round(sum(bool(v.get("passed")) for v in values) / len(values), 4),
            "check_rates": {
                name: round(
                    sum(bool(v.get("checks", {}).get(name)) for v in values if name in v.get("checks", {}))
                    / sum(1 for v in values if name in v.get("checks", {})),
                    4,
                )
                for name in check_names
            },
        }
    await store.update_run(
        run_id, status="done", item_count=total, avg_score=avg, recall_rate=recall_rate,
        folder_scores=folder_scores, capability_scores=capability_scores, finished=True,
    )
    return avg


class EvalRunner:
    """进程内异步评测执行器。schedule() 建 run 行并起后台任务,立即返回 run。"""

    def __init__(
        self,
        *,
        store: EvalStore,
        repo,
        vectors: VectorStore,
        embedder: EmbeddingProvider,
        llm_complete_provider: Callable[[], LlmComplete] = lambda: default_complete,
        llm_config_provider: Callable[[], LLMConfig] = config_from_settings,
        max_concurrent: int = 2,
    ):
        self._store = store
        self._repo = repo
        self._vectors = vectors
        self._embedder = embedder
        self._llm_complete_provider = llm_complete_provider
        self._llm_config_provider = llm_config_provider
        self.max_concurrent = max_concurrent
        self._tasks: set[asyncio.Task] = set()

    def active_count(self) -> int:
        return len(self._tasks)

    def has_capacity(self) -> bool:
        return len(self._tasks) < self.max_concurrent

    async def schedule(
        self, project_id: UUID, *, trigger: str = "manual", note: str = "",
        folder_id: UUID | None = None,
    ) -> EvalRun:
        items = await self._store.list_items(project_id, only_enabled=True, folder_id=folder_id)
        cfg = self._llm_config_provider()
        run = EvalRun(
            project_id=project_id, folder_id=folder_id, status="pending", trigger=trigger, note=note,
            model=getattr(cfg, "model", None), item_count=len(items),
        )
        await self._store.create_run(run)
        if not items:
            await self._store.update_run(run.id, status="done", item_count=0, finished=True)
            return run
        task = asyncio.create_task(self._run(run.id, project_id, items, cfg))
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)
        return run

    async def _run(self, run_id: UUID, project_id: UUID, items: list[EvalItem], cfg: LLMConfig) -> None:
        try:
            avg = await run_evaluation(
                store=self._store, repo=self._repo, vectors=self._vectors, embedder=self._embedder,
                llm_config=cfg, project_id=project_id, run_id=run_id, items=items,
                llm_complete=self._llm_complete_provider(),
            )
            logger.info("eval run %s 完成:%d 题,avg=%s", run_id, len(items), avg)
        except Exception as e:  # noqa: BLE001 - 任务边界
            logger.error("eval run %s 失败:%s", run_id, e)
            await self._store.update_run(run_id, status="error", error=str(e), finished=True)
