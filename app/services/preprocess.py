"""文件预处理:把上传的文档字节抽成纯文本,供 ingest 分析。

替代原项目 Rust 端的 preprocess_file。重型解析库按需懒加载。
支持:纯文本/代码/md/csv/json/xml、html、pdf、docx、pptx、xlsx。
图片/音视频:返回空文本(无可抽取文字)。其余:抛 UnsupportedFileType。
"""

from __future__ import annotations

import io
from html.parser import HTMLParser

# 直接按 UTF-8 解码的纯文本类扩展名
TEXT_EXTS = {
    "txt", "md", "mdx", "rtf", "log", "csv", "tsv", "json", "jsonl", "ndjson",
    "yaml", "yml", "xml", "svg", "ini", "cfg", "conf", "toml",
    # 常见代码文件
    "py", "js", "ts", "tsx", "jsx", "java", "c", "cpp", "h", "go", "rs", "rb",
    "php", "sh", "bash", "sql", "css", "scss", "html_raw",
}
IMAGE_EXTS = {"png", "jpg", "jpeg", "gif", "webp", "bmp", "tiff", "tif", "ico", "heic", "heif"}
MEDIA_EXTS = {"mp4", "webm", "mov", "avi", "mkv", "mp3", "wav", "ogg", "flac", "m4a"}


class UnsupportedFileType(Exception):
    def __init__(self, ext: str):
        super().__init__(f"不支持的文件类型: .{ext}")
        self.ext = ext


def _ext(filename: str) -> str:
    return filename.rsplit(".", 1)[-1].lower() if "." in filename else ""


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._skip = False
        self.parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self._skip = True

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._skip = False

    def handle_data(self, data):
        if not self._skip and data.strip():
            self.parts.append(data.strip())


def _html_to_text(data: bytes) -> str:
    p = _TextExtractor()
    p.feed(data.decode("utf-8", errors="replace"))
    return "\n".join(p.parts)


def _pdf_to_text(data: bytes) -> str:
    from pypdf import PdfReader

    reader = PdfReader(io.BytesIO(data))
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def _docx_to_text(data: bytes) -> str:
    from docx import Document

    doc = Document(io.BytesIO(data))
    return "\n".join(p.text for p in doc.paragraphs)


def _pptx_to_text(data: bytes) -> str:
    from pptx import Presentation

    prs = Presentation(io.BytesIO(data))
    out: list[str] = []
    for slide in prs.slides:
        for shape in slide.shapes:
            if shape.has_text_frame:
                out.append(shape.text_frame.text)
    return "\n".join(out)


def _xlsx_to_text(data: bytes) -> str:
    from openpyxl import load_workbook

    wb = load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    rows: list[str] = []
    for ws in wb.worksheets:
        for row in ws.iter_rows(values_only=True):
            rows.append("\t".join("" if c is None else str(c) for c in row))
    return "\n".join(rows)


def extract_text(filename: str, data: bytes) -> str:
    """主入口:按扩展名分派。1"""
    ext = _ext(filename)
    if ext in ("html", "htm"):
        return _html_to_text(data)
    if ext in TEXT_EXTS:
        return data.decode("utf-8", errors="replace")
    if ext == "pdf":
        return _pdf_to_text(data)
    if ext == "docx":
        return _docx_to_text(data)
    if ext == "pptx":
        return _pptx_to_text(data)
    if ext == "xlsx":
        return _xlsx_to_text(data)
    if ext in IMAGE_EXTS or ext in MEDIA_EXTS:
        return ""  # 无可抽取文字(图像/音视频)
    raise UnsupportedFileType(ext)
