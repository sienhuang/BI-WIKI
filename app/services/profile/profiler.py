"""用户画像提炼:某 uid 近期对话 → cadence 门控 → LLM 辩证提炼 → upsert UserProfile。

设计原则(docs/self-evolution-design.md §15,照抄 hermes 的克制):
  - **cadence 门控**:自上次提炼(source_cursor)以来新增对话轮数 < min_turns → 跳过,不提炼(省成本、滤抖动)。
  - **稳定性(硬护栏,代码保证)**:LLM 提出的领域/口径**首次出现只落 tentative、不注入**;
    下一轮再次出现才转正为 active。单次/一次性信号绝不被固化。min_support 作为软约束写进 prompt。
  - **尊重用户编辑**:locked_fields 里的字段自动提炼不覆盖(可见可纠偏)。
  - **失败不清空**:LLM 调用/解析失败 → 返回 None,保留旧画像不动。
"""

from __future__ import annotations

import json
import logging
import re
from datetime import datetime, timedelta
from typing import Awaitable, Callable
from uuid import UUID

from app.domain.models import UserProfile, utcnow
from app.domain.repository import WikiRepository
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.types import ChatMessage, LLMConfig, Role

logger = logging.getLogger("biwiki.profile")

LlmComplete = Callable[[LLMConfig, list[ChatMessage]], Awaitable[str]]

_PROFILE_FIELDS = ("role", "domains", "terms", "style")


def _parse_dt(s: str) -> datetime | None:
    if not s:
        return None
    try:
        return datetime.fromisoformat(s)
    except (ValueError, TypeError):
        return None


def _parse_profile(raw: str) -> dict | None:
    """解析 LLM 输出的 JSON 对象(容忍 markdown 围栏 / 前后杂字)。失败返回 None。"""
    s = (raw or "").strip()
    if not s:
        return None
    s = re.sub(r"^```(?:json)?\s*|\s*```$", "", s, flags=re.MULTILINE).strip()
    a, b = s.find("{"), s.rfind("}")
    if a == -1 or b <= a:
        return None
    try:
        data = json.loads(s[a : b + 1])
    except (json.JSONDecodeError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _norm_domains(v) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for x in v or []:
        t = str(x).strip()
        if t and t.lower() not in seen:
            seen.add(t.lower())
            out.append(t)
    return out


def _norm_terms(v) -> list[dict]:
    out: list[dict] = []
    seen: set[str] = set()
    for x in v or []:
        if isinstance(x, dict) and str(x.get("term", "")).strip():
            term, meaning = str(x["term"]).strip(), str(x.get("meaning", "")).strip()
        elif isinstance(x, str) and x.strip():
            term, meaning = x.strip(), ""
        else:
            continue
        if term.lower() in seen:
            continue
        seen.add(term.lower())
        out.append({"term": term, "meaning": meaning})
    return out


def render_profile_block(profile: UserProfile | None, max_chars: int = 500) -> str:
    """把画像的 **active 字段**(不含 tentative)渲染成注入 system prompt 的文本块。

    profile 为空 / `enabled=False` / 全空 → 返回空串(等价于不注入)。超 max_chars 截断。
    tentative(未转正的候选)**绝不注入**——那是阶段 A 的稳定性护栏,注入只用已转正的稳定项。
    """
    if profile is None or not profile.enabled:
        return ""
    lines: list[str] = []
    if profile.role:
        lines.append(f"- 角色:{profile.role}")
    if profile.domains:
        lines.append(f"- 常问领域:{'、'.join(profile.domains)}")
    if profile.terms:
        kv = ";".join(
            f"{t.get('term')}={t.get('meaning', '')}" for t in profile.terms if t.get("term")
        )
        if kv:
            lines.append(f"- 个人口径:{kv}")
    if profile.style:
        lines.append(f"- 偏好风格:{profile.style}")
    text = "\n".join(lines)
    if len(text) > max_chars:
        text = text[:max_chars].rstrip() + "…"
    return text


def _existing_text(p: UserProfile) -> str:
    terms = "; ".join(f"{t.get('term')}={t.get('meaning', '')}" for t in p.terms) or "(空)"
    return "\n".join([
        f"角色:{p.role or '(空)'}",
        f"常问领域:{'、'.join(p.domains) or '(空)'}",
        f"个人口径:{terms}",
        f"偏好风格:{p.style or '(空)'}",
    ])


def _promote_domains(
    prev_active: list[str], prev_tent: list[str], candidate: list[str]
) -> tuple[list[str], list[str]]:
    """跨版本转正:候选领域若上轮已 active/tentative→转正 active;首次出现→落 tentative。

    上轮 tentative 里本轮没再出现的 = 一次性 → 丢弃(不带入)。返回 (active, tentative)。
    """
    active_l = {d.lower() for d in prev_active}
    tent_l = {d.lower() for d in prev_tent}
    active = list(prev_active)
    tentative: list[str] = []
    for d in candidate:
        dl = d.lower()
        if dl in active_l:
            continue
        if dl in tent_l:
            active.append(d)          # 复现 → 转正
            active_l.add(dl)
        else:
            tentative.append(d)        # 首现 → 候选,等复现
    return active, tentative


def _promote_terms(
    prev_active: list[dict], prev_tent: list[dict], candidate: list[dict]
) -> tuple[list[dict], list[dict]]:
    """同 _promote_domains,但按 term 键去重/转正,meaning 取候选最新值。"""
    active_keys = {t["term"].lower() for t in prev_active}
    tent_map = {t["term"].lower(): t for t in prev_tent}
    active = list(prev_active)
    tentative: list[dict] = []
    for t in candidate:
        k = t["term"].lower()
        if k in active_keys:
            continue
        if k in tent_map:
            active.append(t)           # 复现 → 转正
            active_keys.add(k)
        else:
            tentative.append(t)        # 首现 → 候选
    return active, tentative


async def refine_user_profile(
    *,
    repo: WikiRepository,
    llm_complete: LlmComplete,
    llm_config: LLMConfig,
    prompts: PromptRegistry,
    project_id: UUID,
    owner_uid: str,
    lookback_days: int,
    min_turns: int,
    min_support: int,
    max_terms: int,
) -> UserProfile | None:
    """读某 uid 近期对话 → cadence 门控 → LLM 辩证提炼 → upsert。

    返回更新后的 UserProfile;因门控/失败未更新时返回 None(旧画像保持不动)。
    """
    existing = await repo.get_user_profile(project_id, owner_uid) or UserProfile(
        project_id=project_id, owner_uid=owner_uid
    )
    cutoff = utcnow() - timedelta(days=max(0, lookback_days))
    cursor_dt = _parse_dt(existing.source_cursor)

    # ① 收集该 uid 在 lookback 窗口内的问答轮(严格按 owner_uid,不含无主对话)
    convs = [
        c for c in await repo.list_conversations(project_id) if c.owner_uid == owner_uid
    ]
    turns: list[tuple[datetime, str, str]] = []   # (created_at, question, answer)
    new_count = 0
    for conv in convs:
        msgs = await repo.list_messages(conv.id)
        for i, m in enumerate(msgs):
            if m.role != "user" or not (m.content or "").strip():
                continue
            ts = m.created_at
            if ts and ts < cutoff:
                continue
            ans = msgs[i + 1] if i + 1 < len(msgs) and msgs[i + 1].role == "assistant" else None
            turns.append((ts, m.content.strip(), (ans.content if ans else "").strip()))
            if cursor_dt is None or (ts and ts > cursor_dt):
                new_count += 1

    # ② cadence 门控(护栏):新增轮数不足 → 不提炼(含幂等:同批第二次跑 new_count=0)
    if new_count < max(1, min_turns):
        logger.info(
            "profile: 项目 %s uid %s 新增 %d 轮 < min_turns %d,跳过",
            project_id, owner_uid, new_count, min_turns,
        )
        return None

    turns.sort(key=lambda t: (t[0] or cutoff))
    latest_ts = max((t[0] for t in turns if t[0]), default=None)

    # ③ 组对话摘要喂 LLM(取最近 60 轮,问题截断防超长)
    recent = turns[-60:]
    convo_text = "\n".join(
        f"{i + 1}. 问:{q[:200]}" + (f"  答:{a[:80]}" if a else "")
        for i, (_, q, a) in enumerate(recent)
    )

    # ④ LLM 辩证提炼(带上一版画像;失败/解析不出 → 返回 None,不清空旧画像)
    try:
        sys_prompt = await prompts.render(project_id, "refine", {}, "profile")
        user = await prompts.render(
            project_id, "refine_user",
            {"existing": _existing_text(existing), "conversations": convo_text,
             "min_support": min_support},
            "profile",
        )
        out = await llm_complete(
            llm_config,
            [ChatMessage(role=Role.system, content=sys_prompt),
             ChatMessage(role=Role.user, content=user)],
        )
    except Exception as e:  # noqa: BLE001 - LLM 调用异常:保留旧画像,不更新
        logger.warning("profile LLM 提炼失败,保留旧画像: %s", e)
        return None
    data = _parse_profile(out)
    if data is None:
        logger.warning("profile LLM 输出无法解析,保留旧画像")
        return None

    cand_role = str(data.get("role") or "").strip()
    cand_style = str(data.get("style") or "").strip()
    cand_domains = _norm_domains(data.get("domains"))
    cand_terms = _norm_terms(data.get("terms"))
    locked = set(existing.locked_fields or [])
    prev_tent = existing.tentative if isinstance(existing.tentative, dict) else {}

    # ⑤ 合并:locked 字段保持不动;domains/terms 走跨版本转正(硬护栏);role/style 取最新综述
    if "domains" in locked:
        domains, tent_domains = existing.domains, list(prev_tent.get("domains", []))
    else:
        domains, tent_domains = _promote_domains(
            existing.domains, list(prev_tent.get("domains", [])), cand_domains
        )
    if "terms" in locked:
        terms, tent_terms = existing.terms, list(prev_tent.get("terms", []))
    else:
        terms, tent_terms = _promote_terms(
            existing.terms, _norm_terms(prev_tent.get("terms")), cand_terms
        )
        terms = terms[: max(1, max_terms)]
    role = existing.role if "role" in locked else (cand_role or existing.role)
    style = existing.style if "style" in locked else (cand_style or existing.style)

    updated = UserProfile(
        id=existing.id,
        project_id=project_id,
        owner_uid=owner_uid,
        role=role,
        domains=domains,
        terms=terms,
        style=style,
        tentative={"domains": tent_domains, "terms": tent_terms},
        enabled=existing.enabled,
        locked_fields=existing.locked_fields,
        version=existing.version + 1,
        source_cursor=latest_ts.isoformat() if latest_ts else existing.source_cursor,
        updated_at=utcnow(),
        updated_by="profiler",
    )
    saved = await repo.upsert_user_profile(updated)
    logger.info(
        "profile: 项目 %s uid %s 更新至 v%d(领域 %d 项,口径 %d 项,候选 %d 项)",
        project_id, owner_uid, saved.version, len(saved.domains), len(saved.terms),
        len(tent_domains) + len(tent_terms),
    )
    return saved
