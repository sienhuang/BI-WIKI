"""reviews:把 ctx.reviews(矛盾/缺页/建议/疑似重复 draft)落库成 ReviewItem。"""

from __future__ import annotations

from app.domain.models import ReviewItem
from app.services.ingest.context import IngestContext
from app.services.ingest.steps.base import step


@step("reviews")
async def reviews(ctx: IngestContext, cfg: dict) -> None:
    for rv in ctx.reviews:
        await ctx.svc.repo.create_review(
            ReviewItem(
                project_id=ctx.project.id,
                type=rv.type,
                title=rv.title,
                description=rv.description,
                options=rv.options,
                search_queries=rv.search,
                pages=rv.pages,
                source_id=ctx.source.id,
            )
        )
