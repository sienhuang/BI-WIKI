"""从页面正文提取 [[wikilink]] 目标(移植自原 wiki-graph.ts 的 extractWikilinks)。

支持 [[slug]] 与 [[slug|别名]];取 | 前的部分作为目标 slug。
"""

from __future__ import annotations

import re

_WIKILINK = re.compile(r"\[\[([^\]]+)\]\]")


def extract_wikilinks(body: str) -> list[str]:
    out: list[str] = []
    for m in _WIKILINK.finditer(body or ""):
        target = m.group(1).split("|")[0].strip()
        if target:
            out.append(target)
    return out
