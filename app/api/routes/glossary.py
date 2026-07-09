"""自进化④:glossary 词条挖掘路由(阶段 A,手动触发)。

  POST /api/v1/projects/{pid}/glossary/mine
  → 扫最近问答挖高频未覆盖业务词 → LLM 结构化 → 逐条建 type=glossary-term 的 review。
  只建 review、不直接建页;人工在 review 队列点「建词条」才落 glossary 页(护栏)。
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.api.deps import (
    get_embedder,
    get_llm_complete,
    get_repo,
    get_vectors,
    verify_project_access,
)
from app.config import get_settings
from app.domain.repository import WikiRepository
from app.services.glossary.enrich import GlossaryEnrichResult, enrich_glossary_expansions
from app.services.glossary.measure import GlossaryImpactResult, measure_glossary_impact
from app.services.glossary.miner import propose_and_review
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import config_from_settings

router = APIRouter(
    prefix="/projects/{project_id}",
    tags=["glossary"],
    dependencies=[Depends(verify_project_access)],
)


class MineResult(BaseModel):
    created: int   # 新建的词条候选 review 数


class EnrichRequest(BaseModel):
    slugs: list[str] | None = None   # apply 时只写这些词条 slug;None=写全部匹配到的


class MeasureRequest(BaseModel):
    questions: list[str]                    # 举证问题(建词条前后各跑一次检索)
    slug: str | None = None                 # 被度量的 glossary 页;读其 expansions 派生 recall glob
    expansions: list[str] | None = None     # 显式给 expansions(优先于从 slug 解析)


@router.post("/glossary/mine", response_model=MineResult, status_code=202)
async def mine_glossary(
    project_id: UUID,
    lookback_days: int | None = None,
    max_candidates: int | None = None,
    repo: WikiRepository = Depends(get_repo),
    llm_complete=Depends(get_llm_complete),
) -> MineResult:
    """扫最近问答挖 glossary 候选,逐条建 review。参数缺省时用配置默认。"""
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")
    s = get_settings()
    created = await propose_and_review(
        repo=repo,
        llm_complete=llm_complete,
        llm_config=config_from_settings(),
        prompts=PromptRegistry(repo),
        project_id=project_id,
        lookback_days=lookback_days if lookback_days is not None else s.glossary_mining_lookback_days,
        min_freq=s.glossary_mining_min_freq,
        min_users=s.glossary_mining_min_users,
        max_candidates=max_candidates if max_candidates is not None else s.glossary_mining_max_candidates,
        weak_score=s.glossary_mining_weak_score,
    )
    return MineResult(created=created)


@router.post("/glossary/enrich", response_model=GlossaryEnrichResult)
async def enrich_glossary(
    project_id: UUID,
    apply: bool = False,
    min_evidence: int = 1,
    body: EnrichRequest | None = None,
    repo: WikiRepository = Depends(get_repo),
) -> GlossaryEnrichResult:
    """从已入库 metric/entity 页,给 glossary 词条补「对应库/前缀」。

    apply=false(默认):只返回候选映射(预览);apply=true:把库前缀写进词条页。
    body.slugs 非空时(apply 模式):只写这些勾选的词条;缺省=写全部匹配到的。
    """
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")
    return await enrich_glossary_expansions(
        repo=repo, project_id=project_id, apply=apply, min_evidence=min_evidence,
        only_slugs=(body.slugs if body else None),
    )


@router.post("/glossary/measure", response_model=GlossaryImpactResult)
async def measure_glossary(
    project_id: UUID,
    body: MeasureRequest,
    repo: WikiRepository = Depends(get_repo),
    vectors=Depends(get_vectors),
    embedder=Depends(get_embedder),
    llm_complete=Depends(get_llm_complete),
) -> GlossaryImpactResult:
    """阶段 C:对举证问题跑 before(原查询)/after(强制改写)两次检索,量化词条对检索的贡献。

    数值(before/after 的 avg top-score 与 recall)可直接抄进设计文档进度日志。
    """
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")
    return await measure_glossary_impact(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=llm_complete, llm_config=config_from_settings(),
        project_id=project_id, questions=body.questions,
        slug=body.slug, expansions=body.expansions,
    )
