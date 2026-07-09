"""自进化①:eval → refine 靶向闭环(阶段 A,仅缺页)。

eval 每轮已逐题算出 score(裁判分)+ recall_hit(金标页是否被检索到),全量落库,
但**分数无人消费**。本模块读最近一次运行的逐题结果,把失败信号**靶向**成 review:

  缺页 = recall_hit 为 False 的题(有金标却没被检索到)→ 建「建页」review。
  弱答 = recall_hit 非 False 但 score 低的题(页在、答不好)→ 建「富化」review(靶向检索到的页)。

只建 review、**从不直接补页/富化**——人工审批是最终护栏(与 glossary miner 同调)。
analyzer 纯确定性、不调 LLM:只把 eval 已有的题/金标/召回明细/裁判理由搬进 review 做举证,
生成/改写内容留给审批后的 apply_create_page / apply_enrich_page(建页侧零新增代码)。

阶段 B+ 再加:弱类(folder 持续低分 → 靶向提炼,需跨轮历史 + RefineAgent 按 slug 限定范围)。
"""

from __future__ import annotations

import logging
from uuid import UUID

from pydantic import BaseModel, Field

from app.domain.models import ReviewItem, ReviewStatus
from app.domain.repository import WikiRepository
from app.services.eval.store import EvalStore

logger = logging.getLogger("biwiki.eval")


class WeakPoint(BaseModel):
    """一个从 eval 失败信号归类出的知识库薄弱点。"""

    kind: str                                       # missing-page | weak-answer
    question: str = ""                              # 触发的失败问题
    folder: str = "默认"
    target_slugs: list[str] = Field(default_factory=list)  # 缺页=金标 expected_slugs;弱答=检索到的 refs
    score: float | None = None                      # 裁判分(有则带上)
    reason: str = ""                                # 裁判理由(弱答举证:为何答不好)
    ref_slugs: list[str] = Field(default_factory=list)     # 该题实际检索到的页


def _ref_slugs(refs: list[dict]) -> list[str]:
    """从 EvalResult.refs 里取检索到的页 slug(容忍不同字段名)。"""
    out: list[str] = []
    for r in refs or []:
        slug = r.get("slug") or r.get("page_slug") or r.get("id")
        if slug:
            out.append(str(slug))
    return out


async def analyze_run(
    *,
    store: EvalStore,
    project_id: UUID,
    run_id: UUID,
    weak_score: float = 60.0,
    weak_folder_score: float = 60.0,
    min_runs: int = 2,
) -> list[WeakPoint]:
    """读 EvalRun + 逐题 EvalResult(+ 对应 EvalItem 金标)→ 归类薄弱点。纯确定性,不调 LLM。

    逐题(至多归一类,缺页优先):
      - 缺页  = recall_hit is False(有金标却没检索到)→ 靶向 expected_slugs。
      - 弱答  = 非缺页 且 score < weak_score 且有检索到的页 → 靶向那些 refs 页。
    跨轮(粗粒度):
      - 弱类  = 某 folder 最近 min_runs 轮 done 运行的 avg 均 < weak_folder_score → 靶向该类本轮检索到的页并集。
    运行不存在 / 未完成 → 返回 []。
    """
    run = await store.get_run(project_id, run_id)
    if run is None or run.status != "done":
        return []

    results = await store.list_results(run_id)
    folder_refs: dict[str, set[str]] = {}   # folder -> 本轮该类题检索到的页(供弱类靶向)
    weak: list[WeakPoint] = []
    for r in results:
        refs = _ref_slugs(r.refs)
        folder_refs.setdefault(r.folder, set()).update(refs)
        if r.recall_hit is False:
            # 缺页:取金标 slug 作召回目标(item 可能已被改/删 → 尽力而为)。
            expected: list[str] = []
            if r.item_id is not None:
                item = await store.get_item(project_id, r.item_id)
                if item is not None:
                    expected = list(item.expected_slugs)
            weak.append(WeakPoint(
                kind="missing-page", question=r.question, folder=r.folder,
                target_slugs=expected, score=r.score, reason=r.reason, ref_slugs=refs,
            ))
        elif r.score is not None and r.score < weak_score and refs:
            # 弱答:页在(检索到了)但答分低 → 富化检索到的页(靶向 refs)。
            weak.append(WeakPoint(
                kind="weak-answer", question=r.question, folder=r.folder,
                target_slugs=refs, score=r.score, reason=r.reason, ref_slugs=refs,
            ))

    weak += await _weak_folders(
        store, project_id, run, weak_folder_score, min_runs, folder_refs
    )
    return weak


async def _weak_folders(
    store: EvalStore, project_id: UUID, run, weak_folder_score: float,
    min_runs: int, folder_refs: dict[str, set[str]],
) -> list[WeakPoint]:
    """跨最近 min_runs 轮 done 运行:某 folder 的 avg 持续 < 阈值 → 一个 weak-folder 薄弱点。

    护栏:数据不足 min_runs 轮不判(滤单轮抖动);folder 必须在每轮都有分且都低才算。
    """
    if min_runs < 1:
        return []
    recent = [r for r in await store.list_runs(project_id, limit=max(min_runs * 4, 20))
              if r.status == "done"][:min_runs]
    if len(recent) < min_runs:
        return []

    out: list[WeakPoint] = []
    for fname in (run.folder_scores or {}):
        avgs = []
        for rr in recent:
            fs = (rr.folder_scores or {}).get(fname)
            if not fs or fs.get("avg") is None:
                avgs = []
                break
            avgs.append(fs["avg"])
        if avgs and all(a < weak_folder_score for a in avgs):
            out.append(WeakPoint(
                kind="weak-folder",
                question=f"[{fname}] 该类评测最近 {min_runs} 轮持续低分",
                folder=fname,
                target_slugs=sorted(folder_refs.get(fname, set())),
                reason=f"最近 {min_runs} 轮该类均分持续 < {weak_folder_score:.0f}",
            ))
    return out


def _build_description(wp: WeakPoint) -> str:
    """review.description:人类可读举证——失败问题 + 目标 + 检索明细 + 裁判理由。"""
    if wp.kind == "weak-folder":
        lines = [f"评测类别「**{wp.folder}**」{wp.reason}(该领域知识可能整体偏薄)。"]
        if wp.target_slugs:
            lines.append(f"该类涉及的页:{'、'.join(wp.target_slugs[:10])}")
        lines += ["", "建议对上述页做靶向提炼/建模,系统性补强该类知识。"]
        return "\n".join(lines)

    if wp.kind == "weak-answer":
        lines = [f"评测中问题「**{wp.question}**」检索到了页但回答质量偏低(页在、答不好)。"]
        if wp.score is not None:
            lines.append(f"本题裁判分:{wp.score:.0f}。")
        if wp.target_slugs:
            lines.append(f"待富化的页:{'、'.join(wp.target_slugs[:5])}")
        if wp.reason:
            lines.append(f"裁判理由:{wp.reason}")
        lines += ["", "建议据此问题富化上述页(补口径/字段/示例),使下轮评测答分抬升。"]
        return "\n".join(lines)

    # missing-page
    lines = [f"评测中问题「**{wp.question}**」召回未命中金标(该类知识库可能缺页)。"]
    if wp.score is not None:
        lines.append(f"本题裁判分:{wp.score:.0f}。")
    if wp.target_slugs:
        lines.append(f"期望检索到(金标 slug):{'、'.join(wp.target_slugs)}")
    if wp.ref_slugs:
        lines.append(f"实际检索到:{'、'.join(wp.ref_slugs[:5])}")
    else:
        lines.append("实际检索到:(空——一个相关页都没检索到)")
    lines += ["", "建议据此问题补一个知识页,使下轮评测能召回。"]
    return "\n".join(lines)


# 薄弱点类型 → (review 类型, 建 review 的动作标签)。弱类复用 enrich-page/富化 机制,靶向该类涉及页。
_KIND_REVIEW = {
    "missing-page": ("missing-page", "建页"),
    "weak-answer": ("enrich-page", "富化"),
    "weak-folder": ("enrich-page", "富化"),
}


async def propose_reviews(
    *,
    repo: WikiRepository,
    store: EvalStore,
    project_id: UUID,
    run_id: UUID,
    weak_score: float = 60.0,
    weak_folder_score: float = 60.0,
    min_runs: int = 2,
    max_reviews: int = 20,
) -> int:
    """analyze_run → 去重(对 open reviews)→ 逐薄弱点建「建页」/「富化」review。返回新建数。

    去重:同一 (review 类型, 失败问题/类别) 若已有 open review 覆盖则跳过(定时器反复醒也不重复)。
    """
    weak = await analyze_run(
        store=store, project_id=project_id, run_id=run_id,
        weak_score=weak_score, weak_folder_score=weak_folder_score, min_runs=min_runs,
    )
    if not weak:
        return 0

    # 已被 open review 覆盖的 (类型, 失败问题):问题文本进了 search_queries / title。
    open_reviews = await repo.list_reviews(project_id, ReviewStatus.open)
    covered: set[tuple[str, str]] = set()
    for rv in open_reviews:
        if rv.type not in ("missing-page", "enrich-page"):
            continue
        for q in [*rv.search_queries, rv.title]:
            covered.add((rv.type, q.strip()))

    created = 0
    for wp in weak:
        if created >= max(1, max_reviews):
            break
        rtype, action = _KIND_REVIEW[wp.kind]
        q = wp.question.strip()
        if not q or (rtype, q) in covered:
            continue
        await repo.create_review(
            ReviewItem(
                project_id=project_id,
                type=rtype,
                title=q[:80],
                description=_build_description(wp),
                options=[action, "忽略"],
                search_queries=[q],
                pages=wp.target_slugs[:50],
            )
        )
        covered.add((rtype, q))
        created += 1
    logger.info("eval-feedback: 项目 %s 运行 %s 新建 %d 条靶向 review", project_id, run_id, created)
    return created
