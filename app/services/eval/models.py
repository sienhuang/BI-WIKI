"""评估领域模型(纯 Pydantic)。与 ORM 在 store 层互转。"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Literal
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


EvalTarget = Literal["chat", "agent_chain", "agent_loop"]


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class EvalFolder(BaseModel):
    """评测集的文件夹(一个评测套件)。"""

    id: UUID = Field(default_factory=uuid4)
    project_id: UUID
    name: str
    created_at: datetime = Field(default_factory=_utcnow)
    item_count: int = 0  # 该文件夹下题目数(列表时回填,便于前端展示)


class EvalItem(BaseModel):
    """评测集里的一道题,归属某个文件夹。"""

    id: UUID = Field(default_factory=uuid4)
    project_id: UUID
    folder_id: UUID | None = None        # 所属文件夹;None = 默认(未归类)
    folder_name: str = "默认"            # 文件夹名(列表时回填,便于展示)
    question: str
    target: EvalTarget = "chat"             # chat=普通问答；agent_chain=固定链路 NL2SQL
    agent_execute: bool = False              # 仅 agent_chain；仍受部署级执行总闸保护
    reference_answer: str | None = None  # 参考答案/要点(可选);填了裁判会对照
    expected_slugs: list[str] = Field(default_factory=list)  # 金标页模式(支持 glob 通配符 */?);任一检索页命中即算召回成功
    recall_goal: str | None = None       # 召回要求(自然语言);填了则由 LLM 判定检索页是否满足
    criteria: dict = Field(default_factory=dict)  # Agent:SQL/结果/动作等确定性验收标准
    tags: list[str] = Field(default_factory=list)
    enabled: bool = True
    created_at: datetime = Field(default_factory=_utcnow)
    updated_at: datetime = Field(default_factory=_utcnow)


class EvalResult(BaseModel):
    """某次运行里某道题的结果。"""

    id: UUID = Field(default_factory=uuid4)
    run_id: UUID
    item_id: UUID | None = None
    question: str
    target: EvalTarget = "chat"
    folder: str = "默认"
    reference_answer: str | None = None
    answer: str = ""
    score: float | None = None  # 0-100
    recall_hit: bool | None = None  # 召回是否命中金标(hit@k);None=该题无金标
    reason: str = ""
    refs: list[dict] = Field(default_factory=list)
    details: dict = Field(default_factory=dict)  # agent_chain 的接地表/SQL/校验/执行详情
    metrics: dict = Field(default_factory=dict)  # 按 target 计算的能力检查与 pass/fail
    created_at: datetime = Field(default_factory=_utcnow)


class EvalRun(BaseModel):
    """一次评测运行(聚合)。"""

    id: UUID = Field(default_factory=uuid4)
    project_id: UUID
    folder_id: UUID | None = None  # 本轮针对的文件夹;None = 全部
    status: str = "pending"  # pending|running|done|error
    trigger: str = "manual"  # manual|scheduled
    model: str | None = None
    note: str = ""
    item_count: int = 0
    done_count: int = 0  # 已完成(打分)的题数;运行中据 EvalResult 行数回填,用于进度展示
    avg_score: float | None = None
    recall_rate: float | None = None  # 召回成功率:有金标的题里 hit@k 占比(无金标题则为 None)
    # 各文件夹的得分明细:{folder_name: {"avg": float, "count": int, "recall": float, "recall_count": int}}
    folder_scores: dict[str, dict] = Field(default_factory=dict)
    capability_scores: dict[str, dict] = Field(default_factory=dict)  # target→pass/check rates
    error: str | None = None
    created_at: datetime = Field(default_factory=_utcnow)
    finished_at: datetime | None = None
