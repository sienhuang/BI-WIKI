"""页面「相关洞察」回写工具(中立 util,refine 与 ingest 共用,互不依赖)。

二次提炼产出的 concept/finding 反查 wikilink 后,把要点回写进被引用的 entity 页:
- frontmatter.derived_insights = [{"from": 知识页slug, "point": 要点}]
- body 末尾一个带标记的「## 相关洞察(二次提炼)」段(幂等替换)

幂等:每次按标记 strip 旧段再 append 新段;re-ingest 时 persist 也用它从 carry-forward 的
frontmatter 重建该段,保证表页正文始终含这些业务词(让"搜 dau 命中表本身"成立)。
"""

from __future__ import annotations

INSIGHT_HEADING = "## 相关洞察(二次提炼)"


def render_insights_section(insights: list[dict]) -> str:
    """每条洞察:**标题**(高信号业务词)+ 关于本表的具体摘录 + 溯源链接。"""
    lines = [INSIGHT_HEADING, ""]
    for i in insights:
        title = (i.get("title") or "").strip()
        point = (i.get("point") or "").strip()
        src = i.get("from", "")
        head = f"- **{title}**" if title else "-"
        if point:
            head += f":{point}"
        head += f"(来源 [[{src}]])"
        lines.append(head)
    return "\n".join(lines)


def strip_insights_section(body: str) -> str:
    """去掉已有的「相关洞察」段(它总在末尾,从标记到结尾整段删)。"""
    idx = (body or "").find(INSIGHT_HEADING)
    return body[:idx].rstrip() if idx >= 0 else (body or "")


def apply_insights(body: str, insights: list[dict]) -> str:
    """把 insights 幂等地写进 body 末尾;insights 为空则只清除旧段。"""
    base = strip_insights_section(body)
    if not insights:
        return base
    return (base.rstrip() + "\n\n" + render_insights_section(insights)).strip()
