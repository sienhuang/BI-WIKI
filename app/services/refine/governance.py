"""纯规则数据治理扫描器(知识库二次提炼 P1)。

输入轻量 `TableInfo` 投影 + 已连通 slug 集合,输出 `GovFinding` 列表;**无 I/O、纯函数、可单测**。
扫描器与 web/DB 解耦,便于将来把整个 refine 包拆成独立 agent(见 docs/knowledge-refinement-design.md §11)。
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field


@dataclass
class TableInfo:
    """一张表的轻量投影(从 entity 页抽出,避免在内存里搬全量 body)。"""

    slug: str
    database: str
    table: str
    layer: str = ""
    weight: float = 1.0
    table_comment: str = ""   # 表级注释;"" = 缺失


@dataclass
class GovFinding:
    kind: str            # unconfirmed_layer | env_duplicate | missing_comment | orphan_table
    title: str
    body_md: str
    affected: list[str] = field(default_factory=list)
    count: int = 0
    make_review: bool = False


# 未确认分层的判定值(layer 为这些或空 → 未确认)
_UNCONFIRMED = {"", "(待确认)", "（待确认）", "unknown", "未知", "none"}
# 环境后缀:同一张表跨这些环境变体重复
ENV_SUFFIXES = ("_test", "_dev", "_aliyun", "_indev", "_prod", "_uat", "_staging", "_pre")
_SAMPLE_N = 30


def _is_unconfirmed(layer: str) -> bool:
    return (layer or "").strip() in _UNCONFIRMED


def base_db(db: str) -> str:
    """去掉环境后缀拿到基准库名(ml_ods_test → ml_ods)。"""
    d = (db or "").strip().lower()
    for suf in ENV_SUFFIXES:
        if d.endswith(suf) and len(d) > len(suf):
            return d[: -len(suf)]
    return d


def _sample_md(slugs: list[str], n: int = _SAMPLE_N) -> str:
    lines = [f"- [[{s}]]" for s in slugs[:n]]
    if len(slugs) > n:
        lines.append(f"- …(还有 {len(slugs) - n} 张略)")
    return "\n".join(lines)


def scan_unconfirmed_layer(tables: list[TableInfo]) -> GovFinding | None:
    hit = [t for t in tables if _is_unconfirmed(t.layer)]
    if not hit:
        return None
    hit.sort(key=lambda t: t.weight, reverse=True)
    slugs = [t.slug for t in hit]
    body = (
        f"共 **{len(hit)}** 张表的分层未确认(layer 为「(待确认)」或空)。"
        f"分层缺失会影响权威性判定与检索排序,建议优先补全分层归属。\n\n"
        f"## 样例(按重要度排序)\n{_sample_md(slugs)}"
    )
    return GovFinding("unconfirmed_layer", "数据治理:分层待确认的表", body, slugs, len(hit), make_review=True)


def scan_env_duplicates(tables: list[TableInfo]) -> GovFinding | None:
    groups: dict[tuple[str, str], list[TableInfo]] = defaultdict(list)
    for t in tables:
        groups[(base_db(t.database), t.table)].append(t)
    dups = {k: v for k, v in groups.items() if len({x.database for x in v}) >= 2}
    if not dups:
        return None
    affected: list[str] = []
    lines: list[str] = []
    for (_bdb, tbl), members in sorted(dups.items(), key=lambda kv: len(kv[1]), reverse=True)[:_SAMPLE_N]:
        affected.extend(x.slug for x in members)
        shown = " / ".join(f"[[{x.slug}]]" for x in members[:6]) + ("…" if len(members) > 6 else "")
        lines.append(f"- **{tbl}** 跨 {len({x.database for x in members})} 套环境:{shown}")
    body = (
        f"发现 **{len(dups)}** 组「同名表跨多套环境(test/dev/aliyun/indev/prod…)重复」。"
        f"重复表稀释检索、抬高治理成本,建议确认权威环境、其余标注或下线。\n\n"
        f"## 样例(按环境数排序)\n" + "\n".join(lines)
    )
    return GovFinding("env_duplicate", "数据治理:跨环境重复的表", body, affected, len(dups), make_review=True)


def scan_missing_comments(tables: list[TableInfo]) -> GovFinding | None:
    hit = [t for t in tables if not (t.table_comment or "").strip()]
    if not hit:
        return None
    hit.sort(key=lambda t: t.weight, reverse=True)
    slugs = [t.slug for t in hit]
    body = (
        f"共 **{len(hit)}** 张表缺少表级注释,只能靠表名猜业务含义,降低可发现性与可治理性。"
        f"建议补注释。\n\n## 样例(按重要度排序)\n{_sample_md(slugs)}"
    )
    return GovFinding("missing_comment", "数据治理:缺少表注释", body, slugs, len(hit), make_review=False)


def scan_orphan_tables(tables: list[TableInfo], connected_slugs: set[str]) -> GovFinding | None:
    hit = [t for t in tables if t.slug not in connected_slugs]
    if not hit:
        return None
    hit.sort(key=lambda t: t.weight, reverse=True)
    slugs = [t.slug for t in hit]
    body = (
        f"共 **{len(hit)}** 张表在图谱里孤立(无任何血缘/引用边),"
        f"可能是废弃表或血缘缺失,建议核查。\n\n## 样例(按重要度排序)\n{_sample_md(slugs)}"
    )
    return GovFinding("orphan_table", "数据治理:无血缘的孤儿表", body, slugs, len(hit), make_review=False)


def run_all(tables: list[TableInfo], connected_slugs: set[str]) -> list[GovFinding]:
    """跑全部规则,返回非空 finding 列表。"""
    candidates = [
        scan_unconfirmed_layer(tables),
        scan_env_duplicates(tables),
        scan_missing_comments(tables),
        scan_orphan_tables(tables, connected_slugs),
    ]
    return [f for f in candidates if f is not None]
