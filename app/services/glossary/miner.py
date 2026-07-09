"""glossary 候选挖掘:真实问答 → 抽词 → 缺映射信号 → 门控 → LLM 结构化 → 建 review。

设计原则(照抄 hermes 的克制):
  - 客户端先抽词并按 min_freq/min_users 门控(护栏在此,滤掉一次性/个人口癖),LLM 只做结构化;
  - miner 只建 review,**从不直接建页**——人工审批是最终护栏;
  - LLM/解析失败一律静默降级(返回已挖到的裸候选),不阻断。
"""

from __future__ import annotations

import json
import logging
import re
from datetime import timedelta
from typing import Awaitable, Callable
from uuid import UUID

from app.domain.models import ReviewItem, utcnow
from app.domain.repository import PageFilter, WikiRepository
from app.services.glossary.enrich import build_code_inventory
from app.services.glossary.models import GlossaryCandidate
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.types import ChatMessage, LLMConfig, Role

logger = logging.getLogger("biwiki.glossary")

LlmComplete = Callable[[LLMConfig, list[ChatMessage]], Awaitable[str]]

# 答案里出现这些=模型自己承认答不上来(对齐 _chat_system_default 的兜底话术)→ 强缺映射信号。
_MISS_PATTERNS = re.compile(
    r"不知道|无法回答|知识库(中)?(没有|无|未|找不到)|未(检索|找)到|没有(找到|检索到)相关|无相关|no relevant",
)

# 抽词用:连续中文串(整词,如「无尽对决」)+ ASCII token(含大写缩写 ML/MLBB/DAU)。
_CJK_RUN = re.compile(r"[一-鿿]{2,8}")
_ASCII_TOK = re.compile(r"[A-Za-z][A-Za-z0-9]{1,}")

# 抽词时丢弃的高频功能词/口水词(纯噪音,不可能是业务词)。
_STOP_TERMS = {
    "查询", "多少", "什么", "怎么", "如何", "为什么", "哪些", "这个", "那个", "一下",
    "帮我", "我想", "请问", "可以", "数据", "问题", "以及", "还有", "所有", "情况",
    "the", "and", "for", "you", "how", "what", "why", "sql", "select",
}


def _extract_terms(text: str) -> list[str]:
    """从一条问题里抽候选业务词(去重保序)。不做 bigram——要整词。"""
    terms: list[str] = []
    seen: set[str] = set()
    for m in _CJK_RUN.finditer(text):
        t = m.group(0)
        if t not in seen:
            seen.add(t)
            terms.append(t)
    for m in _ASCII_TOK.finditer(text):
        t = m.group(0)
        low = t.lower()
        if low not in seen:
            seen.add(low)
            terms.append(t)
    return [t for t in terms if t.lower() not in _STOP_TERMS]


def _has_miss_signal(refs: list[dict], content: str, weak_score: float) -> bool:
    """判断这条回答是否带「缺映射信号」:检索/回答没兜住。"""
    if not refs:
        return True                                    # 强:一个都没检索到
    if _MISS_PATTERNS.search(content or ""):
        return True                                    # 强:模型自认不知道
    scores = [float(r.get("score", 0.0) or 0.0) for r in refs]
    return bool(scores) and max(scores) < weak_score   # 弱:检索勉强


def _parse_llm_entries(raw: str) -> list[dict]:
    """解析 LLM 输出的 JSON 数组(容忍 markdown 围栏 / 前后杂字)。失败返回 []。"""
    s = (raw or "").strip()
    if not s:
        return []
    s = re.sub(r"^```(?:json)?\s*|\s*```$", "", s, flags=re.MULTILINE).strip()
    start, end = s.find("["), s.rfind("]")
    if start == -1 or end == -1 or end <= start:
        return []
    try:
        data = json.loads(s[start : end + 1])
    except (json.JSONDecodeError, ValueError):
        return []
    return [d for d in data if isinstance(d, dict) and d.get("term")]


async def mine_glossary_candidates(
    *,
    repo: WikiRepository,
    llm_complete: LlmComplete,
    llm_config: LLMConfig,
    prompts: PromptRegistry,
    project_id: UUID,
    lookback_days: int,
    min_freq: int,
    min_users: int,
    max_candidates: int,
    weak_score: float = 0.3,
) -> list[GlossaryCandidate]:
    """扫最近问答 → 抽高频未覆盖业务词 → 缺映射信号加权 → LLM 提炼 → 返回候选。"""
    cutoff = utcnow() - timedelta(days=max(0, lookback_days))

    # ① 聚合带缺映射信号的问题里的候选词
    freq: dict[str, int] = {}            # term(小写归一) -> 命中问题数
    users: dict[str, set[str]] = {}      # term -> 命中用户集
    examples: dict[str, list[str]] = {}  # term -> 举证问题
    display: dict[str, str] = {}         # term(归一) -> 首次出现的原形

    convs = await repo.list_conversations(project_id, owner_uid=None)
    for conv in convs:
        owner = conv.owner_uid or "?"
        msgs = await repo.list_messages(conv.id)
        for i, m in enumerate(msgs):
            if m.role != "user":
                continue
            # 紧随其后的 assistant 回答(缺映射信号看它)
            ans = msgs[i + 1] if i + 1 < len(msgs) and msgs[i + 1].role == "assistant" else None
            if ans is None or (ans.created_at and ans.created_at < cutoff):
                continue
            if not _has_miss_signal(ans.references, ans.content, weak_score):
                continue
            for term in _extract_terms(m.content):
                key = term.lower()
                if key not in freq:
                    freq[key] = 0
                    users[key] = set()
                    examples[key] = []
                    display[key] = term
                freq[key] += 1
                users[key].add(owner)
                if len(examples[key]) < 5 and m.content not in examples[key]:
                    examples[key].append(m.content.strip())

    if not freq:
        return []

    # ② 去重:已被现有 glossary 覆盖的词丢弃;同时从 KB 建代号清单(供 LLM 填 expansions)
    all_pages = await repo.list_pages(project_id, PageFilter(limit=5000))
    gloss_pages = [p for p in all_pages if p.type == "glossary"]
    covered = " ".join(f"{p.title} {p.body}" for p in gloss_pages).lower()
    code_inv = build_code_inventory(all_pages)

    # ③ 门控 + 排序(护栏):min_freq / min_users / 未覆盖,按 freq×用户数 降序取 top-N
    kept = [
        k for k in freq
        if freq[k] >= min_freq and len(users[k]) >= min_users and display[k].lower() not in covered
    ]
    kept.sort(key=lambda k: (freq[k] * len(users[k]), freq[k]), reverse=True)
    kept = kept[: max(1, max_candidates)]
    if not kept:
        return []

    candidates = [
        GlossaryCandidate(
            term=display[k], freq=freq[k], user_count=len(users[k]),
            example_questions=examples[k],
        )
        for k in kept
    ]


    # ④ LLM 结构化(拿不准就少写/留空,不臆造)。失败静默返回裸候选。
    existing = "\n".join(f"- {p.title}" for p in gloss_pages[:50]) or "(暂无)"
    # 可用库前缀/代号清单:让 LLM 从这里挑着填 expansions(不在清单里的一律不填 → 护栏)
    codes_str = "、".join(
        f"{c}({n})" for c, n in sorted(code_inv.items(), key=lambda kv: -kv[1])
    ) or "(无)"
    listing = "\n".join(
        f"{i + 1}. {c.term}(命中 {c.freq} 次 / {c.user_count} 人)"
        f" 例:{' / '.join(c.example_questions[:2])}"
        for i, c in enumerate(candidates)
    )
    try:
        sys_prompt = await prompts.render(project_id, "glossary_propose", {}, "search")
        user = await prompts.render(
            project_id, "glossary_propose_user",
            {"candidates": listing, "existing": existing, "codes": codes_str}, "search",
        )
        out = await llm_complete(
            llm_config,
            [ChatMessage(role=Role.system, content=sys_prompt),
             ChatMessage(role=Role.user, content=user)],
        )
    except Exception as e:  # noqa: BLE001 - LLM 调用异常才降级为保留全部裸候选
        logger.warning("glossary LLM 结构化失败,退化裸候选: %s", e)
        return candidates

    # LLM 成功时它就是「什么是业务词」的裁判:只保留它返回的词条(口水词被它省掉即丢弃)。
    # 解析不出任何条目 = 格式故障,而非「全部拒绝」→ 保守退化为裸候选,交人工。
    entries = {str(e["term"]).lower(): e for e in _parse_llm_entries(out)}
    if not entries:
        logger.warning("glossary LLM 输出无法解析,退化裸候选")
        return candidates
    kept: list[GlossaryCandidate] = []
    for c in candidates:
        e = entries.get(c.term.lower())
        if not e:
            continue  # LLM 判定为非业务词/口水词 → 丢弃
        c.aliases = [str(x) for x in (e.get("aliases") or []) if str(x).strip()]
        c.expansions = [str(x) for x in (e.get("expansions") or []) if str(x).strip()]
        c.note = str(e.get("note") or "").strip()
        kept.append(c)
    return kept


def _build_description(c: GlossaryCandidate) -> str:
    """review.description = 人类可读举证 + 末尾一个 ```json 块(供 apply_create_glossary 解析)。"""
    lines = [
        f"团队问答中反复出现的业务词「**{c.term}**」尚未进入词表。",
        f"命中 {c.freq} 次问题、{c.user_count} 个用户。",
    ]
    if c.aliases:
        lines.append(f"别名/简称:{'、'.join(c.aliases)}")
    if c.expansions:
        lines.append(f"建议展开为:{'、'.join(c.expansions)}")
    if c.note:
        lines.append(f"说明:{c.note}")
    if c.example_questions:
        lines.append("举证问题:")
        lines += [f"- {q}" for q in c.example_questions]
    payload = json.dumps(c.model_dump(), ensure_ascii=False, indent=2)
    lines += ["", "```json", payload, "```"]
    return "\n".join(lines)


async def propose_and_review(
    *,
    repo: WikiRepository,
    llm_complete: LlmComplete,
    llm_config: LLMConfig,
    prompts: PromptRegistry,
    project_id: UUID,
    lookback_days: int,
    min_freq: int,
    min_users: int,
    max_candidates: int,
    weak_score: float = 0.3,
) -> int:
    """mine → 逐条 create_review(type='glossary-term')。返回新建 review 数。"""
    candidates = await mine_glossary_candidates(
        repo=repo, llm_complete=llm_complete, llm_config=llm_config, prompts=prompts,
        project_id=project_id, lookback_days=lookback_days, min_freq=min_freq,
        min_users=min_users, max_candidates=max_candidates, weak_score=weak_score,
    )
    created = 0
    for c in candidates:
        await repo.create_review(ReviewItem(
            project_id=project_id,
            type="glossary-term",
            title=f"{c.term}(词条候选)",
            description=_build_description(c),
            options=["建词条", "忽略"],
            search_queries=c.example_questions[:5],
        ))
        created += 1
    logger.info("glossary-miner: 项目 %s 新建 %d 条词条候选 review", project_id, created)
    return created
