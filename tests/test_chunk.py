"""Markdown 分块测试。"""

from __future__ import annotations

from app.services.chunk import chunk_markdown


def test_small_sections_merge():
    """相邻小节(各远小于 min_chars)应合并成一块,而非碎成多块。"""
    text = "# 概述\n这是概述段落。\n\n## 方法\n方法段落。"
    chunks = chunk_markdown(text)
    assert len(chunks) == 1
    assert "概述段落" in chunks[0].text
    assert "方法段落" in chunks[0].text
    assert chunks[0].heading == "概述"  # 归属其首段内容所在标题


def test_large_sections_stay_separate():
    """各自达到 min_chars 的小节正常按标题切开,且标题路径累积。"""
    text = "# A\n" + ("甲" * 400) + "\n\n## B\n" + ("乙" * 400)
    chunks = chunk_markdown(text, max_chars=1500, min_chars=300)
    assert len(chunks) == 2
    assert chunks[0].heading == "A"
    assert chunks[1].heading == "A > B"


def test_min_chars_floor():
    """连续多个微小节合并后,块数应远少于小节数(发生了合并),非碎块。"""
    text = "\n".join(f"## h{i}\n小节{i}内容。" for i in range(40))
    chunks = chunk_markdown(text, max_chars=1500, min_chars=300)
    assert len(chunks) < 40
    assert all(len(c.text) >= 300 for c in chunks[:-1])  # 末块允许不足下限


def test_long_section_is_split():
    body = "段。" * 2000  # 远超 max_chars
    chunks = chunk_markdown("# H\n" + body, max_chars=500)
    assert len(chunks) >= 2
    assert all(c.heading == "H" for c in chunks)


def test_empty_returns_nothing():
    assert chunk_markdown("") == []
