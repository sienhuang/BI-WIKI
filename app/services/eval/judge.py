"""LLM 裁判:对一个问答给准确性打分(0-100)+ 理由。

有参考答案 → 对照参考判断事实是否一致;无参考答案 → 看回答是否被检索上下文支撑、
是否自洽、有无明显臆造。强约束输出 JSON,解析失败时降级(score=None)。
"""

from __future__ import annotations

import json
import re
from fnmatch import fnmatch
from typing import Awaitable, Callable
from uuid import UUID

from app.services.ingest.prompt_registry import PromptRegistry, render_default
from app.services.llm.types import ChatMessage, LLMConfig, Role

LlmComplete = Callable[[LLMConfig, list[ChatMessage]], Awaitable[str]]


async def _eval_system(prompts: PromptRegistry | None, project_id: UUID | None, key: str) -> str:
    """裁判 system 提示。category='eval' —— prompts+project_id 给定则走 DB(可在线改),否则代码种子。"""
    if prompts is not None and project_id is not None:
        return await prompts.render(project_id, key, {}, "eval")
    return render_default("eval", key, {})


def _refs_brief(refs: list[dict] | None) -> str:
    if not refs:
        return "(本次没有检索到任何页)"
    return "\n".join(
        f"- {r.get('slug', '')} | {r.get('title', '')}({r.get('type', '')})" for r in refs
    )


async def judge_recall(
    llm_complete: LlmComplete,
    llm_config: LLMConfig,
    *,
    expected_slugs: list[str] | None,
    recall_goal: str | None,
    refs: list[dict] | None,
    prompts: PromptRegistry | None = None,
    project_id: UUID | None = None,
) -> bool | None:
    """召回是否命中。返回 True/False;无任何召回标准 → None(不计入召回率)。

    1) 通配符(glob)模式:expected_slugs 每条当模式,任一检索 slug 命中任一模式即 True;
    2) 自然语言:填了 recall_goal 时,LLM 判断检索页是否满足要求(通配符没命中才兜底走)。
    """
    patterns = [p.strip() for p in (expected_slugs or []) if p.strip()]
    goal = (recall_goal or "").strip()
    if not patterns and not goal:
        return None  # 无标准 → 不计召回
    slugs = [str(r.get("slug", "")) for r in (refs or [])]
    # 1) 通配符匹配(确定、免费)
    if patterns and any(fnmatch(s, p) for p in patterns for s in slugs):
        return True
    if not goal:
        return False  # 只有通配符且没命中
    # 2) 自然语言判定(LLM)
    try:
        out = await llm_complete(
            llm_config,
            [
                ChatMessage(role=Role.system, content=await _eval_system(prompts, project_id, "recall")),
                ChatMessage(
                    role=Role.user,
                    content=f"## 召回要求\n{goal}\n\n## 检索到的页面\n{_refs_brief(refs)}\n\n只输出 JSON。",
                ),
            ],
        )
    except Exception:  # noqa: BLE001 - 判定失败 → 不计,避免污染召回率
        return None
    m = re.search(r"\{.*\}", out or "", re.DOTALL)
    if not m:
        return None
    try:
        return bool(json.loads(m.group(0)).get("recall"))
    except (json.JSONDecodeError, ValueError):
        return None

def _parse(text: str) -> tuple[float | None, str]:
    """从 LLM 输出里抠出 {score, reason}。容错:找第一个 JSON 对象。"""
    m = re.search(r"\{.*\}", text or "", re.DOTALL)
    if not m:
        return None, (text or "").strip()[:500]
    try:
        obj = json.loads(m.group(0))
    except (json.JSONDecodeError, ValueError):
        return None, (text or "").strip()[:500]
    score = obj.get("score")
    try:
        score = float(score)
        score = max(0.0, min(100.0, score))
    except (TypeError, ValueError):
        score = None
    return score, str(obj.get("reason") or "").strip()[:1000]


def build_judge_user(question: str, answer: str, reference: str | None, refs: list[dict] | None) -> str:
    parts = [f"## 问题\n{question}", f"## 回答\n{answer or '(空回答)'}"]
    if reference:
        parts.append(f"## 参考答案(事实基准)\n{reference}")
    else:
        parts.append("## 参考答案\n(无,请依据下方引用上下文与常识判断)")
    if refs:
        cites = "、".join(r.get("title") or r.get("slug") or "" for r in refs) or "(无)"
        parts.append(f"## 回答时命中的引用页\n{cites}")
    parts.append('现在只输出 JSON:{"score": <0-100整数>, "reason": "<简述>"}')
    return "\n\n".join(parts)


async def judge_answer(
    llm_complete: LlmComplete,
    llm_config: LLMConfig,
    *,
    question: str,
    answer: str,
    reference: str | None = None,
    refs: list[dict] | None = None,
    prompts: PromptRegistry | None = None,
    project_id: UUID | None = None,
) -> tuple[float | None, str]:
    """返回 (score 0-100 或 None, reason)。LLM 调用失败时返回 (None, 错误说明)。"""
    messages = [
        ChatMessage(role=Role.system, content=await _eval_system(prompts, project_id, "judge")),
        ChatMessage(role=Role.user, content=build_judge_user(question, answer, reference, refs)),
    ]
    try:
        out = await llm_complete(llm_config, messages)
    except Exception as e:  # noqa: BLE001
        return None, f"裁判调用失败:{e}"
    return _parse(out)
