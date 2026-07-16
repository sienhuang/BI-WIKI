"""评估持久化:文件夹 + 评测集 CRUD + 运行/结果落库。

题目按文件夹(评测套件)组织。没指定文件夹的题目自动归入项目的「默认」文件夹,
保证每道题都属于某个真实文件夹(模型里不出现游离的 null)。
"""

from __future__ import annotations

from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.infra.db.orm import EvalFolderORM, EvalItemORM, EvalResultORM, EvalRunORM
from app.services.eval.models import EvalFolder, EvalItem, EvalResult, EvalRun

_DEFAULT_FOLDER = "默认"


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


def _folder_to_domain(r: EvalFolderORM, count: int = 0) -> EvalFolder:
    return EvalFolder(
        id=UUID(r.id), project_id=UUID(r.project_id), name=r.name,
        created_at=r.created_at, item_count=count,
    )


def _item_to_domain(r: EvalItemORM, folder_name: str = _DEFAULT_FOLDER) -> EvalItem:
    return EvalItem(
        id=UUID(r.id),
        project_id=UUID(r.project_id),
        folder_id=UUID(r.folder_id) if r.folder_id else None,
        folder_name=folder_name,
        question=r.question,
        target=r.target or "chat",
        agent_execute=bool(r.agent_execute),
        reference_answer=r.reference_answer,
        expected_slugs=list(r.expected_slugs or []),
        recall_goal=r.recall_goal,
        criteria=dict(r.criteria or {}),
        tags=list(r.tags or []),
        enabled=r.enabled,
        created_at=r.created_at,
        updated_at=r.updated_at,
    )


def _run_to_domain(r: EvalRunORM, done_count: int = 0) -> EvalRun:
    return EvalRun(
        id=UUID(r.id),
        project_id=UUID(r.project_id),
        folder_id=UUID(r.folder_id) if r.folder_id else None,
        status=r.status,
        trigger=r.trigger,
        model=r.model,
        note=r.note or "",
        item_count=r.item_count,
        done_count=done_count,
        avg_score=r.avg_score,
        recall_rate=r.recall_rate,
        folder_scores=dict(r.folder_scores or {}),
        capability_scores=dict(r.capability_scores or {}),
        error=r.error,
        created_at=r.created_at,
        finished_at=r.finished_at,
    )


def _result_to_domain(r: EvalResultORM) -> EvalResult:
    return EvalResult(
        id=UUID(r.id),
        run_id=UUID(r.run_id),
        item_id=UUID(r.item_id) if r.item_id else None,
        question=r.question,
        target=r.target or "chat",
        folder=r.folder or _DEFAULT_FOLDER,
        reference_answer=r.reference_answer,
        answer=r.answer,
        score=r.score,
        recall_hit=r.recall_hit,
        reason=r.reason or "",
        refs=list(r.refs or []),
        details=dict(r.details or {}),
        metrics=dict(r.metrics or {}),
        created_at=r.created_at,
    )


class EvalStore:
    def __init__(self, session_factory: async_sessionmaker[AsyncSession]):
        self._sf = session_factory

    # ── 文件夹 ──
    async def ensure_default_folder(self, project_id: UUID) -> EvalFolder:
        """取项目的「默认」文件夹,没有就建。"""
        from uuid import uuid4

        async with self._sf() as s:
            row = (
                await s.execute(
                    select(EvalFolderORM).where(
                        EvalFolderORM.project_id == str(project_id),
                        EvalFolderORM.name == _DEFAULT_FOLDER,
                    )
                )
            ).scalar_one_or_none()
            if row is None:
                row = EvalFolderORM(
                    id=str(uuid4()), project_id=str(project_id),
                    name=_DEFAULT_FOLDER, created_at=_utcnow(),
                )
                s.add(row)
                await s.commit()
            return _folder_to_domain(row)

    async def create_folder(self, project_id: UUID, name: str) -> EvalFolder:
        from uuid import uuid4

        async with self._sf() as s:
            row = EvalFolderORM(
                id=str(uuid4()), project_id=str(project_id),
                name=name.strip() or _DEFAULT_FOLDER, created_at=_utcnow(),
            )
            s.add(row)
            await s.commit()
            return _folder_to_domain(row)

    async def list_folders(self, project_id: UUID) -> list[EvalFolder]:
        async with self._sf() as s:
            folders = (
                await s.execute(
                    select(EvalFolderORM)
                    .where(EvalFolderORM.project_id == str(project_id))
                    .order_by(EvalFolderORM.created_at.asc())
                )
            ).scalars().all()
            counts = dict(
                (
                    await s.execute(
                        select(EvalItemORM.folder_id, func.count())
                        .where(EvalItemORM.project_id == str(project_id))
                        .group_by(EvalItemORM.folder_id)
                    )
                ).all()
            )
            return [_folder_to_domain(f, int(counts.get(f.id, 0))) for f in folders]

    async def get_folder(self, project_id: UUID, folder_id: UUID) -> EvalFolder | None:
        async with self._sf() as s:
            row = await s.get(EvalFolderORM, str(folder_id))
            if row is None or row.project_id != str(project_id):
                return None
            return _folder_to_domain(row)

    async def rename_folder(self, project_id: UUID, folder_id: UUID, name: str) -> EvalFolder | None:
        async with self._sf() as s:
            row = await s.get(EvalFolderORM, str(folder_id))
            if row is None or row.project_id != str(project_id):
                return None
            row.name = name.strip() or row.name
            await s.commit()
            return _folder_to_domain(row)

    async def delete_folder(self, project_id: UUID, folder_id: UUID) -> bool:
        """删文件夹:把其下题目移到「默认」文件夹,不连带删题。"""
        async with self._sf() as s:
            row = await s.get(EvalFolderORM, str(folder_id))
            if row is None or row.project_id != str(project_id):
                return False
            if row.name == _DEFAULT_FOLDER:
                return False  # 默认文件夹不可删
            default = await self.ensure_default_folder(project_id)
            items = (
                await s.execute(
                    select(EvalItemORM).where(EvalItemORM.folder_id == str(folder_id))
                )
            ).scalars().all()
            for it in items:
                it.folder_id = str(default.id)
            await s.delete(row)
            await s.commit()
            return True

    async def _folder_name_map(self, project_id: UUID) -> dict[str, str]:
        async with self._sf() as s:
            rows = (
                await s.execute(
                    select(EvalFolderORM.id, EvalFolderORM.name).where(
                        EvalFolderORM.project_id == str(project_id)
                    )
                )
            ).all()
            return {fid: name for fid, name in rows}

    # ── 评测集 CRUD ──
    async def create_item(self, item: EvalItem) -> EvalItem:
        # 没指定文件夹 → 落进「默认」
        if item.folder_id is None:
            default = await self.ensure_default_folder(item.project_id)
            item = item.model_copy(update={"folder_id": default.id, "folder_name": default.name})
        async with self._sf() as s:
            s.add(EvalItemORM(
                id=str(item.id), project_id=str(item.project_id),
                folder_id=str(item.folder_id) if item.folder_id else None,
                question=item.question, target=item.target, agent_execute=item.agent_execute,
                reference_answer=item.reference_answer,
                expected_slugs=item.expected_slugs, recall_goal=item.recall_goal,
                criteria=item.criteria,
                tags=item.tags, enabled=item.enabled,
                created_at=item.created_at, updated_at=item.updated_at,
            ))
            await s.commit()
        # 回读以回填正确的 folder_name
        return await self.get_item(item.project_id, item.id) or item

    async def list_items(
        self, project_id: UUID, only_enabled: bool = False, folder_id: UUID | None = None
    ) -> list[EvalItem]:
        names = await self._folder_name_map(project_id)
        async with self._sf() as s:
            stmt = select(EvalItemORM).where(EvalItemORM.project_id == str(project_id))
            if only_enabled:
                stmt = stmt.where(EvalItemORM.enabled.is_(True))
            if folder_id is not None:
                stmt = stmt.where(EvalItemORM.folder_id == str(folder_id))
            stmt = stmt.order_by(EvalItemORM.created_at.asc())
            rows = (await s.execute(stmt)).scalars().all()
            return [_item_to_domain(r, names.get(r.folder_id or "", _DEFAULT_FOLDER)) for r in rows]

    async def get_item(self, project_id: UUID, item_id: UUID) -> EvalItem | None:
        names = await self._folder_name_map(project_id)
        async with self._sf() as s:
            row = await s.get(EvalItemORM, str(item_id))
            if row is None or row.project_id != str(project_id):
                return None
            return _item_to_domain(row, names.get(row.folder_id or "", _DEFAULT_FOLDER))

    async def update_item(
        self, project_id: UUID, item_id: UUID,
        *, question: str | None = None, reference_answer: str | None = None,
        folder_id: UUID | None = None, tags: list[str] | None = None, enabled: bool | None = None,
        expected_slugs: list[str] | None = None, recall_goal: str | None = None,
        target: str | None = None, agent_execute: bool | None = None,
        criteria: dict | None = None,
    ) -> EvalItem | None:
        async with self._sf() as s:
            row = await s.get(EvalItemORM, str(item_id))
            if row is None or row.project_id != str(project_id):
                return None
            if question is not None:
                row.question = question
            if target is not None:
                row.target = target
            if agent_execute is not None:
                row.agent_execute = agent_execute
            if criteria is not None:
                row.criteria = criteria
            if reference_answer is not None:
                row.reference_answer = reference_answer or None
            if folder_id is not None:
                row.folder_id = str(folder_id)
            if tags is not None:
                row.tags = tags
            if expected_slugs is not None:
                row.expected_slugs = expected_slugs
            if recall_goal is not None:
                row.recall_goal = recall_goal or None  # 传空串 = 清空
            if enabled is not None:
                row.enabled = enabled
            row.updated_at = _utcnow()
            await s.commit()
        return await self.get_item(project_id, item_id)

    async def delete_item(self, project_id: UUID, item_id: UUID) -> bool:
        async with self._sf() as s:
            row = await s.get(EvalItemORM, str(item_id))
            if row is None or row.project_id != str(project_id):
                return False
            await s.delete(row)
            await s.commit()
            return True

    async def existing_questions(self, project_id: UUID) -> set[str]:
        async with self._sf() as s:
            rows = (
                await s.execute(
                    select(EvalItemORM.question).where(EvalItemORM.project_id == str(project_id))
                )
            ).scalars().all()
            return {q.strip() for q in rows}

    # ── 运行 ──
    async def create_run(self, run: EvalRun) -> EvalRun:
        async with self._sf() as s:
            s.add(EvalRunORM(
                id=str(run.id), project_id=str(run.project_id),
                folder_id=str(run.folder_id) if run.folder_id else None,
                status=run.status, trigger=run.trigger, model=run.model, note=run.note,
                item_count=run.item_count, avg_score=run.avg_score, recall_rate=run.recall_rate,
                folder_scores=run.folder_scores, capability_scores=run.capability_scores,
                error=run.error, created_at=run.created_at, finished_at=run.finished_at,
            ))
            await s.commit()
            return run

    async def update_run(
        self, run_id: UUID, *, status: str | None = None, item_count: int | None = None,
        avg_score: float | None = None, recall_rate: float | None = None,
        folder_scores: dict | None = None,
        capability_scores: dict | None = None,
        error: str | None = None, finished: bool = False,
    ) -> None:
        async with self._sf() as s:
            row = await s.get(EvalRunORM, str(run_id))
            if row is None:
                return
            if status is not None:
                row.status = status
            if item_count is not None:
                row.item_count = item_count
            if avg_score is not None:
                row.avg_score = avg_score
            if recall_rate is not None:
                row.recall_rate = recall_rate
            if folder_scores is not None:
                row.folder_scores = folder_scores
            if capability_scores is not None:
                row.capability_scores = capability_scores
            if error is not None:
                row.error = error
            if finished:
                row.finished_at = _utcnow()
            await s.commit()

    async def get_run(self, project_id: UUID, run_id: UUID) -> EvalRun | None:
        async with self._sf() as s:
            row = await s.get(EvalRunORM, str(run_id))
            if row is None or row.project_id != str(project_id):
                return None
            done = (
                await s.execute(
                    select(func.count()).where(EvalResultORM.run_id == str(run_id))
                )
            ).scalar_one()
            return _run_to_domain(row, int(done or 0))

    async def list_runs(self, project_id: UUID, limit: int = 50) -> list[EvalRun]:
        async with self._sf() as s:
            rows = (
                await s.execute(
                    select(EvalRunORM)
                    .where(EvalRunORM.project_id == str(project_id))
                    .order_by(EvalRunORM.created_at.desc())
                    .limit(limit)
                )
            ).scalars().all()
            # 一次分组计数各 run 的已完成题数(= 已落库结果行数),用于进度展示
            ids = [r.id for r in rows]
            done_map: dict[str, int] = {}
            if ids:
                done_map = dict(
                    (
                        await s.execute(
                            select(EvalResultORM.run_id, func.count())
                            .where(EvalResultORM.run_id.in_(ids))
                            .group_by(EvalResultORM.run_id)
                        )
                    ).all()
                )
            return [_run_to_domain(r, int(done_map.get(r.id, 0))) for r in rows]

    async def add_result(self, result: EvalResult) -> EvalResult:
        async with self._sf() as s:
            s.add(EvalResultORM(
                id=str(result.id), run_id=str(result.run_id),
                item_id=str(result.item_id) if result.item_id else None,
                question=result.question, target=result.target,
                folder=result.folder or _DEFAULT_FOLDER,
                reference_answer=result.reference_answer,
                answer=result.answer, score=result.score, recall_hit=result.recall_hit,
                reason=result.reason, refs=result.refs, details=result.details,
                metrics=result.metrics,
                created_at=result.created_at,
            ))
            await s.commit()
            return result

    async def list_results(self, run_id: UUID) -> list[EvalResult]:
        async with self._sf() as s:
            rows = (
                await s.execute(
                    select(EvalResultORM)
                    .where(EvalResultORM.run_id == str(run_id))
                    .order_by(EvalResultORM.created_at.asc())
                )
            ).scalars().all()
            return [_result_to_domain(r) for r in rows]
