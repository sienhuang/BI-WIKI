"""BI 分析 agent 路由(M0,固定链路)。

  POST /api/v1/projects/{pid}/agent/ask  {question}
  → 接地(glossary 改写 + 检索 entity 表语义)→ 生成候选 SQL → 静态校验 → 返回建议。
  **不执行 SQL**(M0)。执行(只读/限额)是 M1 的事。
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
from app.services.agent.loop import run_agent_loop
from app.services.agent.orchestrator import suggest_sql
from app.services.agent.skills import get_skill_registry
from app.services.agent.sql_gateway import mtbi_cli_executor
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import config_from_settings

router = APIRouter(
    prefix="/projects/{project_id}",
    tags=["agent"],
    dependencies=[Depends(verify_project_access)],
)


class AskRequest(BaseModel):
    question: str
    mode: str = "chain"          # chain=固定链路(一发)| agent=ReAct 多轮循环
    execute: bool = False        # 前端「自动执行」:是否真跑 SQL(仍受后端 agent_execute_enabled 总闸)
    max_tables: int | None = None
    skill_id: str = "auto"       # 仅 agent loop:auto|none|具体 Skill id


class SqlSuggestionOut(BaseModel):
    question: str
    rewritten_query: str
    tables: list[dict]
    sql: str
    explanation: str
    validation: dict
    grounded: bool
    mode: str
    steps: list[dict]
    execution: dict = {}     # M1:执行结果(列/行/是否截断/错误);未执行为空
    answer: str = ""         # M1:基于真实数字的回答;未执行为空
    skill: dict = {}          # Loop 实际加载的 Skill 元数据；未命中/禁用为空


@router.get("/agent/skills", response_model=list[dict])
async def list_agent_skills(
    project_id: UUID,
    repo: WikiRepository = Depends(get_repo),
) -> list[dict]:
    """列出当前可供 Loop Agent 使用的运行时 Skill。"""
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")
    return [skill.as_dict() for skill in get_skill_registry().list()]


@router.post("/agent/ask", response_model=SqlSuggestionOut)
async def agent_ask(
    project_id: UUID,
    body: AskRequest,
    repo: WikiRepository = Depends(get_repo),
    vectors=Depends(get_vectors),
    embedder=Depends(get_embedder),
    llm_complete=Depends(get_llm_complete),
) -> SqlSuggestionOut:
    """自然语言分析问题 → 候选 SQL + 解释 + 静态校验(**不执行**)。

    mode=chain:固定链路(接地→生成→校验,一次成型);
    mode=agent:ReAct 多轮循环(agent 自己找表/看语义/校验/自我纠错)。
    """
    if await repo.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail="project not found")
    if not body.question.strip():
        raise HTTPException(status_code=400, detail="question 不能为空")
    s = get_settings()
    common = dict(
        repo=repo, vectors=vectors, embedder=embedder,
        llm_complete=llm_complete, llm_config=config_from_settings(),
        prompts=PromptRegistry(repo), project_id=project_id,
        question=body.question.strip(),
        max_tables=body.max_tables or s.agent_max_tables,
        row_limit=s.agent_sql_row_limit,
    )
    # 前端「自动执行」勾选才传执行器;是否真跑再由后端总闸 + 静态校验在 execute_sql 内把关
    executor = mtbi_cli_executor if body.execute else None
    if body.mode == "agent":
        registry = get_skill_registry()
        skill = registry.resolve(body.skill_id, body.question)
        if body.skill_id not in {"", "auto", "none"} and skill is None:
            raise HTTPException(status_code=400, detail=f"unknown skill:{body.skill_id}")
        # 循环:agent 可用 run_sql 真跑并自纠错(带 max_sql_runs 护栏)
        result = await run_agent_loop(
            **common, max_steps=s.agent_max_steps,
            executor=executor, max_sql_runs=s.agent_max_sql_runs,
            skill=skill,
            skill_selection=body.skill_id,
        )
    else:
        result = await suggest_sql(**common, executor=executor)
    return SqlSuggestionOut(**result.as_dict())
