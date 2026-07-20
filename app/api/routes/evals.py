"""问答评估路由(挂在某个 project 下)。

评测集:
  GET    /api/v1/projects/{pid}/eval/items                 列评测题
  POST   /api/v1/projects/{pid}/eval/items                 加题
  PUT    /api/v1/projects/{pid}/eval/items/{item_id}       改题
  DELETE /api/v1/projects/{pid}/eval/items/{item_id}       删题
  POST   /api/v1/projects/{pid}/eval/items/import-from-chat  从历史对话导入问题
运行:
  POST   /api/v1/projects/{pid}/eval/runs                  触发一轮评测(异步)
  GET    /api/v1/projects/{pid}/eval/runs                  列运行(趋势)
  GET    /api/v1/projects/{pid}/eval/runs/{run_id}         运行详情 + 逐题结果
"""

from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.api.deps import get_eval_runner, get_eval_store, get_repo, verify_project_access
from app.config import get_settings
from app.domain.repository import WikiRepository
from app.services.eval.feedback import propose_reviews
from app.services.eval.models import EvalFolder, EvalItem, EvalResult, EvalRun, EvalTarget
from app.services.eval.runner import EvalRunner
from app.services.eval.store import EvalStore

router = APIRouter(
    prefix="/projects/{project_id}/eval",
    tags=["eval"],
    dependencies=[Depends(verify_project_access)],
)


# ── 文件夹 ──
class FolderCreate(BaseModel):
    name: str


class FolderUpdate(BaseModel):
    name: str


# ── 评测集 ──
class EvalCriteriaPayload(BaseModel):
    required_sql_terms: list[str] = Field(default_factory=list)
    forbidden_sql_terms: list[str] = Field(default_factory=list)
    expected_result: dict[str, str | int | float | bool | None] | None = None
    answer_min_score: float = Field(default=70, ge=0, le=100)
    expected_actions: list[str] = Field(default_factory=list)
    require_correction: bool = False
    skill_id: str = "auto"
    expected_skill: str | None = None


class ItemCreate(BaseModel):
    question: str
    target: EvalTarget = "chat"
    agent_execute: bool = False
    reference_answer: str | None = None
    expected_slugs: list[str] = []  # 金标页模式(glob 通配符);召回率 hit@k
    recall_goal: str | None = None  # 召回要求(自然语言),LLM 判定
    criteria: EvalCriteriaPayload = Field(default_factory=EvalCriteriaPayload)
    folder_id: UUID | None = None  # 不填 → 落进「默认」文件夹
    tags: list[str] = []
    enabled: bool = True


class ItemUpdate(BaseModel):
    question: str | None = None
    target: EvalTarget | None = None
    agent_execute: bool | None = None
    reference_answer: str | None = None
    expected_slugs: list[str] | None = None
    recall_goal: str | None = None
    criteria: EvalCriteriaPayload | None = None
    folder_id: UUID | None = None
    tags: list[str] | None = None
    enabled: bool | None = None


class ImportFromChat(BaseModel):
    limit: int = 20  # 最多导入多少条(取最近的去重用户问题)
    folder_id: UUID | None = None  # 导入到哪个文件夹;不填 → 默认
    target: EvalTarget = "chat"
    agent_execute: bool = False


class RunCreate(BaseModel):
    note: str = ""
    folder_id: UUID | None = None  # 只评某个文件夹;空=全部


class RunDetail(BaseModel):
    run: EvalRun
    results: list[EvalResult]


class FeedbackResult(BaseModel):
    created: int  # 新建的缺页 review 数


# ── 文件夹 ──
@router.get("/folders", response_model=list[EvalFolder])
async def list_folders(
    project_id: UUID, store: EvalStore = Depends(get_eval_store)
) -> list[EvalFolder]:
    # 保证「默认」文件夹存在,首次进入也能看到
    await store.ensure_default_folder(project_id)
    return await store.list_folders(project_id)


@router.post("/folders", response_model=EvalFolder, status_code=201)
async def create_folder(
    project_id: UUID, payload: FolderCreate, store: EvalStore = Depends(get_eval_store)
) -> EvalFolder:
    if not payload.name.strip():
        raise HTTPException(status_code=400, detail="文件夹名不能为空")
    return await store.create_folder(project_id, payload.name)


@router.put("/folders/{folder_id}", response_model=EvalFolder)
async def rename_folder(
    project_id: UUID, folder_id: UUID, payload: FolderUpdate,
    store: EvalStore = Depends(get_eval_store),
) -> EvalFolder:
    f = await store.rename_folder(project_id, folder_id, payload.name)
    if f is None:
        raise HTTPException(status_code=404, detail="folder not found")
    return f


@router.delete("/folders/{folder_id}", status_code=204)
async def delete_folder(
    project_id: UUID, folder_id: UUID, store: EvalStore = Depends(get_eval_store)
) -> None:
    if not await store.delete_folder(project_id, folder_id):
        raise HTTPException(status_code=400, detail="文件夹不存在或为「默认」(不可删)")


# ── 评测集 ──
@router.get("/items", response_model=list[EvalItem])
async def list_items(
    project_id: UUID, folder_id: UUID | None = None, store: EvalStore = Depends(get_eval_store)
) -> list[EvalItem]:
    return await store.list_items(project_id, folder_id=folder_id)


@router.post("/items", response_model=EvalItem, status_code=201)
async def create_item(
    project_id: UUID, payload: ItemCreate, store: EvalStore = Depends(get_eval_store)
) -> EvalItem:
    if not payload.question.strip():
        raise HTTPException(status_code=400, detail="question 不能为空")
    item = EvalItem(
        project_id=project_id, question=payload.question.strip(),
        target=payload.target, agent_execute=payload.agent_execute,
        reference_answer=payload.reference_answer or None,
        expected_slugs=payload.expected_slugs, recall_goal=payload.recall_goal or None,
        criteria=payload.criteria.model_dump(exclude_none=True),
        folder_id=payload.folder_id, tags=payload.tags, enabled=payload.enabled,
    )
    return await store.create_item(item)


@router.put("/items/{item_id}", response_model=EvalItem)
async def update_item(
    project_id: UUID, item_id: UUID, payload: ItemUpdate,
    store: EvalStore = Depends(get_eval_store),
) -> EvalItem:
    item = await store.update_item(
        project_id, item_id,
        question=payload.question, reference_answer=payload.reference_answer,
        target=payload.target, agent_execute=payload.agent_execute,
        folder_id=payload.folder_id, tags=payload.tags, enabled=payload.enabled,
        expected_slugs=payload.expected_slugs, recall_goal=payload.recall_goal,
        criteria=(payload.criteria.model_dump(exclude_none=True) if payload.criteria else None),
    )
    if item is None:
        raise HTTPException(status_code=404, detail="eval item not found")
    return item


@router.delete("/items/{item_id}", status_code=204)
async def delete_item(
    project_id: UUID, item_id: UUID, store: EvalStore = Depends(get_eval_store)
) -> None:
    if not await store.delete_item(project_id, item_id):
        raise HTTPException(status_code=404, detail="eval item not found")


@router.post("/items/import-from-chat", response_model=list[EvalItem])
async def import_from_chat(
    project_id: UUID,
    payload: ImportFromChat,
    store: EvalStore = Depends(get_eval_store),
    repo: WikiRepository = Depends(get_repo),
) -> list[EvalItem]:
    """把历史对话里的用户问题去重后导入评测集(取最近 limit 条,跳过已存在的)。"""
    existing = await store.existing_questions(project_id)
    # 收集所有会话的用户消息(按时间倒序,新的优先)
    convs = await repo.list_conversations(project_id)
    seen: set[str] = set(existing)
    questions: list[str] = []
    for c in convs:
        msgs = await repo.list_messages(c.id)
        for m in msgs:
            if m.role != "user":
                continue
            q = m.content.strip()
            if not q or q in seen:
                continue
            seen.add(q)
            questions.append(q)
    questions = questions[-payload.limit:] if payload.limit > 0 else questions
    created: list[EvalItem] = []
    for q in questions:
        item = EvalItem(
            project_id=project_id,
            question=q,
            folder_id=payload.folder_id,
            target=payload.target,
            agent_execute=payload.target != "chat" and payload.agent_execute,
            tags=["from-chat"],
        )
        created.append(await store.create_item(item))
    return created


# ── 运行 ──
@router.post("/runs", response_model=EvalRun, status_code=202)
async def trigger_run(
    project_id: UUID,
    payload: RunCreate,
    runner: EvalRunner = Depends(get_eval_runner),
    store: EvalStore = Depends(get_eval_store),
) -> EvalRun:
    items = await store.list_items(project_id, only_enabled=True, folder_id=payload.folder_id)
    if not items:
        detail = "该文件夹下没有启用的题目" if payload.folder_id else "评测集为空,请先添加题目或从对话导入"
        raise HTTPException(status_code=400, detail=detail)
    note = payload.note
    if payload.folder_id:
        folder = await store.get_folder(project_id, payload.folder_id)
        if folder:
            note = (f"[{folder.name}] " + note).strip()
    return await runner.schedule(project_id, trigger="manual", note=note, folder_id=payload.folder_id)


@router.get("/runs", response_model=list[EvalRun])
async def list_runs(
    project_id: UUID, store: EvalStore = Depends(get_eval_store)
) -> list[EvalRun]:
    return await store.list_runs(project_id)


@router.get("/runs/{run_id}", response_model=RunDetail)
async def get_run(
    project_id: UUID, run_id: UUID, store: EvalStore = Depends(get_eval_store)
) -> RunDetail:
    run = await store.get_run(project_id, run_id)
    if run is None:
        raise HTTPException(status_code=404, detail="eval run not found")
    results = await store.list_results(run_id)
    return RunDetail(run=run, results=results)


@router.post("/runs/{run_id}/feedback", response_model=FeedbackResult, status_code=202)
async def run_feedback(
    project_id: UUID,
    run_id: UUID,
    repo: WikiRepository = Depends(get_repo),
    store: EvalStore = Depends(get_eval_store),
) -> FeedbackResult:
    """自进化①:读该运行的失败题 → 缺页建「建页」/ 弱答建「富化」review(去重)。返回新建数。"""
    if await store.get_run(project_id, run_id) is None:
        raise HTTPException(status_code=404, detail="eval run not found")
    s = get_settings()
    created = await propose_reviews(
        repo=repo,
        store=store,
        project_id=project_id,
        run_id=run_id,
        weak_score=s.eval_feedback_weak_score,
        weak_folder_score=s.eval_feedback_weak_folder_score,
        min_runs=s.eval_feedback_min_runs,
        max_reviews=s.eval_feedback_max_reviews,
    )
    return FeedbackResult(created=created)
