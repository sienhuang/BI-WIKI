"""解析 LLM 生成的 FILE / REVIEW 块(移植自原 ingest.ts 的 parseFileBlocks/parseReviewBlocks)。

FILE 块:  ---FILE: wiki/<type>/<slug>.md---  ...  ---END FILE---
  内部为 YAML frontmatter + 正文。path 用来推断 type/slug。
REVIEW 块: ---REVIEW: <type> | <title>--- ... ---END REVIEW---
"""

from __future__ import annotations

import re

import yaml
from pydantic import BaseModel, Field

from app.domain.page_types import DIR_TO_TYPE

_FILE_RE = re.compile(r"---FILE:\s*(?P<path>.+?)\s*---\n(?P<content>.*?)\n---END FILE---", re.DOTALL)
_REVIEW_RE = re.compile(
    r"---REVIEW:\s*(?P<type>.+?)\s*\|\s*(?P<title>.+?)\s*---\n(?P<body>.*?)\n---END REVIEW---",
    re.DOTALL,
)
_FRONTMATTER_RE = re.compile(r"^---\n(?P<fm>.*?)\n---\n?(?P<body>.*)$", re.DOTALL)


class ParsedFile(BaseModel):
    rel_path: str
    type: str
    slug: str
    title: str
    body: str
    frontmatter: dict = Field(default_factory=dict)  # 除 type/title 外的其余字段


class ParsedReview(BaseModel):
    type: str
    title: str
    description: str
    options: list[str] = Field(default_factory=list)
    pages: list[str] = Field(default_factory=list)
    search: list[str] = Field(default_factory=list)


def _type_and_slug(path: str, fm: dict) -> tuple[str, str]:
    norm = path.replace("\\", "/")
    slug = norm.rsplit("/", 1)[-1]
    if slug.endswith(".md"):
        slug = slug[:-3]
    # 目录推断 type;退而求其次用 frontmatter.type
    m = re.search(r"wiki/([^/]+)/", norm)
    dir_name = m.group(1) if m else ""
    page_type = fm.get("type") or DIR_TO_TYPE.get(dir_name) or dir_name or "concept"
    return str(page_type), slug


def parse_file_blocks(text: str) -> list[ParsedFile]:
    out: list[ParsedFile] = []
    for m in _FILE_RE.finditer(text):
        path = m.group("path").strip()
        content = m.group("content")

        fm: dict = {}
        body = content
        fmm = _FRONTMATTER_RE.match(content)
        if fmm:
            try:
                fm = yaml.safe_load(fmm.group("fm")) or {}
            except yaml.YAMLError:
                fm = {}
            body = fmm.group("body")
        if not isinstance(fm, dict):
            fm = {}

        page_type, slug = _type_and_slug(path, fm)
        if not slug:
            continue
        title = str(fm.get("title") or slug)

        rest = {k: v for k, v in fm.items() if k not in ("type", "title")}
        out.append(
            ParsedFile(
                rel_path=path,
                type=page_type,
                slug=slug,
                title=title,
                body=body.strip(),
                frontmatter=rest,
            )
        )
    return out


def _kv_list(body: str, key: str, sep: str) -> list[str]:
    for line in body.splitlines():
        if line.strip().upper().startswith(f"{key}:"):
            raw = line.split(":", 1)[1]
            return [p.strip() for p in raw.split(sep) if p.strip()]
    return []


def parse_review_blocks(text: str) -> list[ParsedReview]:
    out: list[ParsedReview] = []
    for m in _REVIEW_RE.finditer(text):
        body = m.group("body")
        # 描述 = 去掉 OPTIONS/PAGES/SEARCH 行后的剩余
        desc_lines = [
            ln
            for ln in body.splitlines()
            if not ln.strip().upper().startswith(("OPTIONS:", "PAGES:", "SEARCH:"))
        ]
        out.append(
            ParsedReview(
                type=m.group("type").strip(),
                title=m.group("title").strip(),
                description="\n".join(desc_lines).strip(),
                options=_kv_list(body, "OPTIONS", "|"),
                pages=_kv_list(body, "PAGES", ","),
                search=_kv_list(body, "SEARCH", "|"),
            )
        )
    return out
