"""Markdown 分块:把页面正文切成适合 embedding 的块(heading 感知)。

策略:按标题分段,段内按字符上限累积;超长段再硬切。每块记录其所属标题路径,
便于检索时定位与展示。移植自原项目 text-chunker 的思路。

为避免"每个标题都硬切一刀 → 碎成一堆几十字小块"(embedding 噪声大),引入**最小块
下限** `min_chars`:遇到新标题时,只有当已积累内容达到下限才切块,否则把这个小节并入
后续内容,直到攒够再切。块归属的标题取其首段内容所在的标题。
"""

from __future__ import annotations

import re

from pydantic import BaseModel

_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")


class Chunk(BaseModel):
    index: int
    heading: str   # 标题路径,如 "背景 > 方法"
    text: str


def _heading_path(stack: list[str]) -> str:
    return " > ".join(h for h in stack if h)


def chunk_markdown(text: str, max_chars: int = 1500, min_chars: int = 300) -> list[Chunk]:
    chunks: list[Chunk] = []
    heading_stack: list[str] = []
    buf: list[str] = []
    heading_now = ""      # 当前所处标题路径
    chunk_heading = ""    # 当前缓冲块归属的标题(缓冲起始时确定)

    def buf_len() -> int:
        return sum(len(x) + 1 for x in buf)

    def flush() -> None:
        nonlocal buf
        body = "\n".join(buf).strip()
        buf = []
        if not body:
            return
        # 超长内容(如无换行的巨型段落)硬切成 max_chars 片
        for i in range(0, len(body), max_chars):
            piece = body[i : i + max_chars].strip()
            if piece:
                chunks.append(Chunk(index=len(chunks), heading=chunk_heading, text=piece))

    for line in text.splitlines():
        m = _HEADING_RE.match(line)
        if m:
            # 遇到新标题:仅当已积累内容达到下限才切块,否则把小节并入后续,避免碎块
            if buf_len() >= min_chars:
                flush()
            level = len(m.group(1))
            title = m.group(2).strip()
            heading_stack = heading_stack[: level - 1]
            while len(heading_stack) < level - 1:
                heading_stack.append("")
            heading_stack.append(title)
            heading_now = _heading_path(heading_stack)
            continue

        if not buf:
            chunk_heading = heading_now   # 块归属 = 其首段内容所在标题
        buf.append(line)
        # 段落累积超过上限就切一块
        if buf_len() >= max_chars:
            flush()

    flush()
    return chunks
