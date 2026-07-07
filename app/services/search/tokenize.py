"""查询分词:CJK 用 bigram(双字),ASCII 按单词。移植自原项目 search.rs 的思路。

中文用 bigram 是因为没有空格分词,用相邻两字组合既能召回又不需要分词器。
"""

from __future__ import annotations

import re

_ASCII_WORD = re.compile(r"[a-z0-9]+")


def _is_cjk(ch: str) -> bool:
    return "一" <= ch <= "鿿"


def tokenize(text: str) -> list[str]:
    text = text.lower()
    tokens: list[str] = []

    # ASCII 单词
    tokens.extend(_ASCII_WORD.findall(text))

    # CJK bigram:连续中文里取相邻两字;单字也保留
    cjk_run: list[str] = []

    def flush_cjk() -> None:
        if not cjk_run:
            return
        if len(cjk_run) == 1:
            tokens.append(cjk_run[0])
        else:
            for i in range(len(cjk_run) - 1):
                tokens.append(cjk_run[i] + cjk_run[i + 1])

    for ch in text:
        if _is_cjk(ch):
            cjk_run.append(ch)
        else:
            flush_cjk()
            cjk_run = []
    flush_cjk()

    # 去重保序
    seen: set[str] = set()
    out: list[str] = []
    for t in tokens:
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out
