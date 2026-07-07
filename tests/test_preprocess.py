"""文件预处理测试。纯文本/HTML/DOCX 走真实解析;不支持类型抛错;图片返回空。"""

from __future__ import annotations

import io

import pytest

from app.services.preprocess import UnsupportedFileType, extract_text


def test_plain_text():
    assert extract_text("a.txt", "你好 world".encode()) == "你好 world"


def test_markdown_and_csv():
    assert extract_text("a.md", b"# Title") == "# Title"
    assert "a,b" in extract_text("d.csv", b"a,b\n1,2")


def test_html_strips_tags_and_scripts():
    html = b"<html><head><style>x{}</style></head><body><p>Hello</p><script>bad()</script></body></html>"
    out = extract_text("p.html", html)
    assert "Hello" in out
    assert "bad()" not in out and "x{}" not in out


def test_docx_roundtrip():
    from docx import Document

    doc = Document()
    doc.add_paragraph("第一段")
    doc.add_paragraph("second paragraph")
    buf = io.BytesIO()
    doc.save(buf)

    out = extract_text("x.docx", buf.getvalue())
    assert "第一段" in out and "second paragraph" in out


def test_image_returns_empty():
    assert extract_text("p.png", b"\x89PNG...") == ""


def test_unsupported_raises():
    with pytest.raises(UnsupportedFileType):
        extract_text("a.exe", b"MZ...")
