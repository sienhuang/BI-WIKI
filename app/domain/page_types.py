"""Wiki 页面类型定义(移植自原项目 src/lib/wiki-page-types.ts)。

类型既是 frontmatter 里的 `type`,也决定导出 Markdown vault 时落到哪个目录。
DB 模式下「目录」只在导出时才有意义;库内只存 type 字段。
"""

# LLM 在生成阶段被允许使用的页面类型(其余由项目 schema 自定义)
GENERATION_WIKI_TYPES: list[str] = [
    "source",
    "entity",
    "concept",
    "glossary",   # 业务词表:维护 业务别名 ↔ 库/表 的映射(供检索词表路由)
    "comparison",
    "query",
    "synthesis",
    "thesis",
    "methodology",
    "finding",
    "metric",     # 指标(chart-index 解析,确定性渲染;含业务口径 + SQL 计算口径)
]

# type → 导出目录(vault 里的 wiki/<dir>/)
TYPE_TO_DIR: dict[str, str] = {
    "entity": "entities",
    "concept": "concepts",
    "glossary": "glossary",
    "source": "sources",
    "query": "queries",
    "comparison": "comparisons",
    "synthesis": "synthesis",
    "finding": "findings",
    "thesis": "thesis",
    "methodology": "methodology",
    "metric": "metrics",
}

# 反向:导出目录 → type
DIR_TO_TYPE: dict[str, str] = {v: k for k, v in TYPE_TO_DIR.items()}


def dir_for_type(page_type: str) -> str:
    """导出时该 type 落到哪个子目录;未知类型直接用 type 名当目录。"""
    return TYPE_TO_DIR.get(page_type, page_type)
