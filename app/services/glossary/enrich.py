"""从已入库的 metric/entity 页,为 glossary 词条补「对应库/前缀」(expansions)。

库映射本就在 KB 里:metric 页 slug=`metric.<游戏代号>.…`、entity 页 slug=`<db>.<table>`。
miner 的 LLM 只看问题文本、抽不出表名,所以自动词条的 expansions 为空——这里用 KB 里的
代号清单去字面匹配词条别名,把库映射回填进 glossary 页正文(改写器读的就是这行)。

护栏:只做字面匹配、绝不臃造;精确相等=高置信,前缀包含=低置信(UI 单独标注);无匹配跳过。
默认 dry-run(apply=False)只返回候选;apply=True 才写库。改写器直接读 DB 的 glossary 页,
写完即生效,无需重建向量索引。
"""

from __future__ import annotations

import re
from uuid import UUID

from pydantic import BaseModel, Field

from app.domain.repository import PageFilter, WikiRepository


class GlossaryEnrichProposal(BaseModel):
    slug: str
    title: str
    aliases: list[str] = Field(default_factory=list)
    exact: list[str] = Field(default_factory=list)      # 精确匹配到的代号(高置信)
    prefix: list[str] = Field(default_factory=list)      # 前缀匹配到的代号(低置信,需确认)
    expansions: list[str] = Field(default_factory=list)  # 拟写入/已写入的库前缀
    applied: bool = False                                # 本次是否已写入该页


class GlossaryEnrichResult(BaseModel):
    applied: bool                                        # 是否为写入模式
    code_inventory: dict[str, int] = Field(default_factory=dict)  # 代号 -> 证据(页)数
    proposals: list[GlossaryEnrichProposal] = Field(default_factory=list)


def _code_from_slug(slug: str, ptype: str) -> str | None:
    """从页 slug 提取库前缀/游戏代号。metric.<code>.* → code;entity 的 db.table → db。"""
    parts = slug.split(".")
    if ptype == "metric" and len(parts) >= 2:
        return parts[1]
    if ptype == "entity" and len(parts) >= 2:
        return parts[0]
    return None


def build_code_inventory(pages, min_evidence: int = 1) -> dict[str, int]:
    """从 KB 页建「库前缀/游戏代号 → 证据(页)数」清单。过滤 common 与低于 min_evidence 的。

    供 enrich(回填已建词条)与 miner(结构化时喂给 LLM 直接填 expansions)共用。
    """
    codes: dict[str, int] = {}
    for p in pages:
        code = _code_from_slug(p.slug, p.type)
        if code and code != "common":
            codes[code] = codes.get(code, 0) + 1
    return {k: v for k, v in codes.items() if v >= max(1, min_evidence)}


def _aliases_from_glossary(title: str, body: str) -> list[str]:
    """从 glossary 页解析别名集(term + 「别名/中文名:」行)。"""
    al = {title.strip()}
    m = re.search(r"别名/中文名[:：](.+)", body)
    if m:
        al |= {x.strip() for x in re.split(r"[、,，]", m.group(1)) if x.strip()}
    return [a for a in al if a]


def _match_codes(
    aliases: list[str], codes: dict[str, int]
) -> tuple[list[str], list[str]]:
    """返回 (exact_codes, prefix_codes)。exact=别名与代号相等;prefix=一方是另一方前缀(短串>=2)。"""
    exact: dict[str, int] = {}
    prefix: dict[str, int] = {}
    for code, cnt in codes.items():
        c = code.lower()
        for a in aliases:
            al = a.lower()
            if al == c:
                exact[code] = cnt
                break
            short = min(len(al), len(c))
            if short >= 2 and (c.startswith(al) or al.startswith(c)):
                prefix.setdefault(code, cnt)
    ex = sorted(exact, key=lambda k: -exact[k])
    pf = sorted((k for k in prefix if k not in exact), key=lambda k: -prefix[k])
    return ex, pf


def _rewrite_body(body: str, expansions: list[str]) -> str:
    """把「对应库/前缀:」行写进 body:有则替换,无则插到别名行之后(否则置顶)。"""
    line = "对应库/前缀:" + "、".join(expansions)
    lines = body.splitlines()
    for i, ln in enumerate(lines):
        if ln.startswith("对应库/前缀"):
            lines[i] = line
            return "\n".join(lines)
    for i, ln in enumerate(lines):
        if ln.startswith("别名/中文名"):
            lines.insert(i + 1, line)
            return "\n".join(lines)
    return line + ("\n" + body if body else "")


async def enrich_glossary_expansions(
    *,
    repo: WikiRepository,
    project_id: UUID,
    apply: bool = False,
    min_evidence: int = 1,
    only_slugs: list[str] | None = None,
) -> GlossaryEnrichResult:
    """扫 KB 建代号清单 → 匹配 glossary 词条别名 → (可选)把库前缀写回词条页。

    only_slugs 非 None 时:apply 模式下只写这些 slug 的词条(前端多选后只写勾选的);
    None=写全部匹配到的(向后兼容)。预览(apply=False)不受影响,始终返回全部候选。
    """
    allp = await repo.list_pages(project_id, PageFilter(limit=5000))
    codes = build_code_inventory(allp, min_evidence)
    selected = set(only_slugs) if only_slugs is not None else None

    proposals: list[GlossaryEnrichProposal] = []
    for p in allp:
        if p.type != "glossary":
            continue
        aliases = _aliases_from_glossary(p.title, p.body)
        exact, prefix = _match_codes(aliases, codes)
        adopt = exact or prefix
        expansions = (adopt + [f"metric.{adopt[0]}.*"]) if adopt else []

        applied = False
        if apply and expansions and (selected is None or p.slug in selected):
            new_body = _rewrite_body(p.body, expansions)
            if new_body != p.body:
                p.body = new_body
                p.content_hash = ""  # 清空以让 upsert 据新 body 重算(否则旧 hash 会被判为未变而跳过)
                await repo.upsert_page(p, editor="glossary-enrich", reason="glossary-enrich")
                applied = True

        proposals.append(GlossaryEnrichProposal(
            slug=p.slug, title=p.title, aliases=aliases,
            exact=exact, prefix=prefix, expansions=expansions, applied=applied,
        ))

    return GlossaryEnrichResult(
        applied=apply,
        code_inventory=dict(sorted(codes.items(), key=lambda kv: -kv[1])),
        proposals=proposals,
    )
