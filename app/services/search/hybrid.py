"""混合检索:关键词 + 向量,用**归一化分数融合**(normalized score fusion)。

两路各自把原始相关度(关键词=字面命中分;向量=纯余弦 raw_score)min-max 归一化到 [0,1],
再按路权重(kw_w/vec_w)做凸组合;页重要度 weight **只在融合后软乘一次**,不预乘进每路分数。
这样避免纯名次 RRF 的两个问题:① 重要度被预乘进分数后污染喂给融合的名次;
② 名次量化把密集分数(如余弦 0.72~0.78 近并列)放大成固定档位、丢掉幅度。
向量命中是 per-chunk,先按页取最高余弦去重。

注:旧的加权 RRF 实现保留在 `_rrf`(备用 / 对比),当前排序不再走它。
"""

from __future__ import annotations

from collections import defaultdict
from uuid import UUID

from pydantic import BaseModel

from app.config import get_settings
from app.domain.models import Page
from app.domain.repository import WikiRepository
from app.infra.vectors.base import VectorStore
from app.services.embedding import EmbeddingProvider
from app.services.search.tokenize import tokenize

RRF_K = 60


class SearchHit(BaseModel):
    slug: str
    title: str
    type: str
    score: float


def _rrf(ranked_ids: list[str], scores: dict[str, float], weight: float = 1.0) -> None:
    """加权 RRF:该路每个命中按 weight × 1/(k+rank+1) 累加到总分。"""
    if weight == 0:
        return
    for rank, pid in enumerate(ranked_ids):
        scores[pid] += weight * (1.0 / (RRF_K + rank + 1))


def _dedupe_pages(page_ids: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for pid in page_ids:
        if pid not in seen:
            seen.add(pid)
            out.append(pid)
    return out


def _minmax(scores: dict[str, float]) -> dict[str, float]:
    """把一路原始分 min-max 归一化到 [0,1]。

    空 → 空;全相等(无区分度) → 全 1.0(该路对所有命中一视同仁,排序交给另一路与页权重)。
    """
    if not scores:
        return {}
    lo, hi = min(scores.values()), max(scores.values())
    if hi <= lo:
        return {k: 1.0 for k in scores}
    return {k: (v - lo) / (hi - lo) for k, v in scores.items()}


async def hybrid_search(
    *,
    repo: WikiRepository,
    vectors: VectorStore,
    embedder: EmbeddingProvider,
    project_id: UUID,
    query: str,
    limit: int = 10,
    kw_weight: float | None = None,
    vec_weight: float | None = None,
    min_weight: float | None = None,
    exact_query: str | None = None,
) -> list[SearchHit]:
    # 权重 + 重要度阈值:未显式传入则用全局配置(默认 1:1)
    s = get_settings()
    kw_w = s.search_kw_weight if kw_weight is None else kw_weight
    vec_w = s.search_vec_weight if vec_weight is None else vec_weight
    min_w = s.search_min_weight if min_weight is None else min_weight
    # 精准匹配锚:原始 query(未被改写打散)优先;用于整段精准命中的压倒性加权
    eq = (exact_query if exact_query is not None else query).strip().lower()

    fetch = max(limit * 3, 200)

    # 关键词路(min_weight 在 SQL 层过滤)。sp.score 已折进页权重,这里除回去拿纯字面相关度。
    kw = await repo.keyword_search(project_id, query, fetch, min_w, exact_query=eq)
    page_cache: dict[str, Page] = {}
    kw_raw: dict[str, float] = {}
    for sp in kw:
        pid = str(sp.page.id)
        w = sp.page.weight if sp.page.weight else 1.0
        kw_raw[pid] = sp.score / w if w else sp.score
        page_cache[pid] = sp.page

    # 向量路(min_weight 下推引擎过滤)。用 raw_score(纯余弦)做相关度,同页多 chunk 取最高。
    vec_raw: dict[str, float] = {}
    try:
        qvec = (await embedder.embed([query]))[0]
        hits = await vectors.search(str(project_id), qvec, fetch, min_w)
        for h in hits:
            if h.raw_score > vec_raw.get(h.page_id, float("-inf")):
                vec_raw[h.page_id] = h.raw_score
    except Exception:  # noqa: BLE001 - 向量不可用时退化为纯关键词
        vec_raw = {}

    # ── 归一化分数融合(替掉纯名次 RRF)──
    # 两路各自 min-max 到 [0,1] 后按路权重凸组合,保留分数幅度;页权重只在融合后软乘一次。
    nkw, nvec = _minmax(kw_raw), _minmax(vec_raw)
    rel: dict[str, float] = defaultdict(float)
    for pid, v in nkw.items():
        rel[pid] += kw_w * v
    for pid, v in nvec.items():
        rel[pid] += vec_w * v
    if not rel:
        return []

    # 候选池:取相关度前若干,物化后乘页权重(重要度软重排)统一排序输出
    pool_ids = [pid for pid, _ in sorted(rel.items(), key=lambda kv: kv[1], reverse=True)]
    pool_ids = pool_ids[: max(limit * 5, 50)]

    do_exact = len(eq) >= 2
    # identity 信号不应被页面 authority 权重淹没：显式写出的长 ASCII 资产标识
    # (benchmark/gameserver 等)命中标题时，在最终融合后加分。排除纯数字和短业务词。
    identifier_anchors = [
        token for token in tokenize(eq)
        if len(token) >= 4 and any("a" <= ch <= "z" for ch in token)
    ]
    scored_pages: list[tuple[Page, float]] = []
    for pid in pool_ids:
        page = page_cache.get(pid)
        if page is None:
            page = await repo.get_page_by_id(project_id, UUID(pid))
        if page is None:
            continue
        w = page.weight if page.weight is not None else 1.0
        final = rel[pid] * w  # 融合相关度 × 页重要度,量级 ≲ (kw_w+vec_w)×max_weight
        title_slug = f"{page.title or ''} {page.slug}".lower()
        if any(anchor in title_slug for anchor in identifier_anchors):
            final += 5.0      # 显式身份锚点压过普通语义相关/高权页
        # 精准匹配压倒性奖励:整段命中标题/正文 → 远超上面的量级,确保精准匹配稳居最前
        if do_exact:
            t = (page.title or "").lower()
            b = (page.body or "").lower()
            if t == eq:
                final += 10.0      # 标题完全等于查询:绝对最高
            elif eq in t:
                final += 5.0       # 查询整段出现在标题
            elif eq in b:
                final += 2.0       # 查询整段出现在正文
        scored_pages.append((page, final))

    scored_pages.sort(key=lambda ps: ps[1], reverse=True)
    return [
        SearchHit(slug=p.slug, title=p.title, type=p.type, score=round(sc, 6))
        for p, sc in scored_pages[:limit]
    ]
