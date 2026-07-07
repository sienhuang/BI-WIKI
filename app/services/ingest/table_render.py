"""表 JSON → wiki 实体页的「确定性渲染器」。

背景:数据资产采集导出的 `tables_page_*.md` 实为 JSON 数组,每个元素是一张表的
完整 schema(全部列 + 物理/采集元数据)。原两步 LLM 管线对这种**高度结构化**输入
有三重信息损耗:① 60k 截断丢掉大半输入;② 一文件几十张表挤进一次调用,模型无法
保留每表全部列;③ 生成式摘要只留「关键字段」,类型/可空/分区/统计/location/guid 全丢。

本模块用**代码**把每张表无损渲染成一页(零丢失、零幻觉、零 token),作为事实底座;
业务含义/分层/血缘/NL2SQL 等「软信息」由 LLM 在其上**增量富化**(见 pipeline 的 enrich)。
每张表一页:slug = 全限定表名(库.表)。
"""

from __future__ import annotations

import json
from typing import TYPE_CHECKING, Any

from app.services.ingest.parser import ParsedFile

if TYPE_CHECKING:
    from app.services.lineage.table_lineage import TableLineageIndex

# 分层关键字 → 标准分层名(按库名/表名前缀启发式判断)
_LAYER_HINTS = [
    ("ods", "ODS(贴源)"),
    ("dwd", "DWD(明细)"),
    ("dws", "DWS(汇总)"),
    ("dwm", "DWM(中间)"),
    ("dim", "DIM(维度)"),
    ("ads", "ADS(应用)"),
    ("dm", "DM(集市)"),
]


def looks_like_table_json(text: str) -> bool:
    """判断一段文本是否为「表元数据 JSON 数组」。

    宽松但有判别力:能解析成 JSON,且为非空 list,首元素是 dict 且含表特征字段。
    """
    s = text.lstrip()
    if not s.startswith("["):
        return False
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, ValueError):
        return False
    if not isinstance(data, list) or not data:
        return False
    head = data[0]
    if not isinstance(head, dict):
        return False
    keys = set(head.keys())
    return ("columns" in keys) and bool(keys & {"fullTableName", "tableName", "databaseName"})


def parse_tables_json(text: str) -> list[dict[str, Any]]:
    """解析为表 dict 列表;非法/非数组时返回空列表(调用方据此回退)。"""
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, ValueError):
        return []
    if not isinstance(data, list):
        return []
    return [t for t in data if isinstance(t, dict)]


def _guess_layer(*names: str | None) -> str:
    for n in names:
        if not n:
            continue
        low = n.lower()
        for kw, label in _LAYER_HINTS:
            # 用分隔符包裹避免误命中(如 'ods' 命中 'methods')
            if low.startswith(kw + "_") or f"_{kw}_" in low or low.endswith("_" + kw) or low == kw:
                return label
    return "(待确认)"


def _full_name(t: dict) -> str:
    return (
        t.get("fullTableName")
        or ".".join(x for x in (t.get("databaseName"), t.get("tableName")) if x)
        or t.get("tableName")
        or "unknown_table"
    )


def _md_escape(v: Any) -> str:
    if v is None:
        return ""
    return str(v).replace("|", "\\|").replace("\n", " ").strip()


def _yesno(v: Any) -> str:
    return "是" if v else ""


def _col_business_type(c: dict) -> str:
    """列的物理类型尽量给全(含 precision/scale/length)。"""
    base = c.get("type") or c.get("data_type") or ""
    return _md_escape(base)


def _auto_weight(db: str | None, meta: dict, lineage_degree: int) -> float:
    """据库环境 + 体量 + 血缘度数派生「重要度」默认权重(检索软重排用)。

    最大信号是**环境**:dev/test/临时/阿里云副本库降权,prod 满权——正好把一堆近似副本表沉下去。
    再用体量(分区行数)和血缘度数(被多少表上下游引用=越核心)微调。范围约 0.1~2.0。
    """
    low = (db or "").lower()
    if "temp" in low or "tmp" in low:
        w = 0.15
    elif "test" in low:
        w = 0.3
    elif "dev" in low:
        w = 0.4
    elif "aliyun" in low:
        w = 0.7
    else:
        w = 1.0  # prod
    # rows = meta.get("partition_row_count") or 0
    # if rows >= 100_000:
    #     w *= 1.3
    # elif rows >= 1_000:
    #     w *= 1.1
    # elif rows == 0:
    #     w *= 0.9  # 空表略降
    if lineage_degree > 0:  # 有上下游引用 = 更核心
        w *= 1.0 + min(lineage_degree * 0.03, 0.4)
    return round(max(0.1, min(w, 2.0)), 3)


def render_table_page(
    t: dict, source_filename: str, lineage: "TableLineageIndex | None" = None
) -> ParsedFile:
    """把一张表的 JSON 无损渲染成一个 entity ParsedFile。

    lineage 给定时,用表级血缘填充「血缘」小节的上下游(否则占位)。
    """
    full = _full_name(t)
    db = t.get("databaseName")
    tbl = t.get("tableName")
    meta = t.get("metadata") or {}
    cols = t.get("columns") or []
    part_keys = t.get("partitionKeys") or meta.get("partition_keys") or []
    prim_keys = t.get("primaryKeys") or []
    layer = _guess_layer(db, tbl)

    # 表级血缘的上下游(也用于「血缘」小节与重要度权重)
    up = lineage.upstream(tbl, full) if lineage else []
    down = lineage.downstream(tbl, full) if lineage else []
    weight = _auto_weight(db, meta, len(up) + len(down))

    # ---- frontmatter:把可机读的结构化事实沉淀进去(便于检索/血缘/NL2SQL) ----
    fm: dict[str, Any] = {
        "type": "entity",
        "title": full,
        "tags": ["table", layer.split("(")[0]] + ([db] if db else []),
        "entity_kind": "table",
        "full_name": full,
        "database": db,
        "table": tbl,
        "table_type": t.get("tableType"),
        "layer": layer,
        "column_count": t.get("columnCount") or len(cols),
        "partition_keys": part_keys,
        "primary_keys": prim_keys,
        "location": meta.get("location"),
        "guid": meta.get("guid"),
        "qualified_name": meta.get("qualifiedName"),
        "latest_partition": meta.get("latestPartition"),
        "table_created_at": t.get("tableCreatedAt"),
        "last_collected_at": t.get("lastCollectedAt"),
        "weight": weight,   # 自动派生的重要度;检索时参与打分。手动置顶用 weight_pin(优先)。
        "sources": [source_filename],
    }
    fm = {k: v for k, v in fm.items() if v not in (None, [], "")}

    # ---- 正文 ----
    lines: list[str] = []
    desc = (t.get("description") or "").strip()
    lines.append(f"**{full}**{(' — ' + desc) if desc else ''}")
    lines.append("")

    # 基本信息
    lines.append("## 基本信息")
    lines.append("")
    info = [
        ("全名", full),
        ("库 / 表", f"{db or '?'} / {tbl or '?'}"),
        ("类型", t.get("tableType")),
        ("分层(推断)", layer),
        ("存储位置", meta.get("location")),
        ("分区键", ", ".join(str(k) for k in part_keys if k is not None) or "(无分区)"),
        ("主键", ", ".join(str(k) for k in prim_keys if k is not None) or "(无)"),
        ("列数", t.get("columnCount") or len(cols)),
        ("是否分区表", _yesno(meta.get("is_partitioned"))),
        ("建表时间", t.get("tableCreatedAt")),
        ("最近采集", t.get("lastCollectedAt")),
        ("更新时间", t.get("updatedAt")),
    ]
    lines.append("| 项 | 值 |")
    lines.append("| --- | --- |")
    for k, v in info:
        if v not in (None, ""):
            lines.append(f"| {k} | {_md_escape(v)} |")
    lines.append("")

    # 列清单(全量,无损)
    lines.append(f"## 列清单({len(cols)} 列)")
    lines.append("")
    lines.append("| # | 字段 | 类型 | 可空 | 主键 | 分区键 | 敏感 | 注释 |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for idx, c in enumerate(cols, 1):
        lines.append(
            "| {pos} | `{name}` | {typ} | {nul} | {pk} | {pt} | {sen} | {cmt} |".format(
                pos=idx,
                name=_md_escape(c.get("name")),
                typ=_col_business_type(c),
                nul=_yesno(c.get("is_nullable")),
                pk=_yesno(c.get("is_primary_key")),
                pt=_yesno(c.get("is_partition_key")),
                sen=_yesno(c.get("is_sensitive")),
                cmt=_md_escape(c.get("comment")),
            )
        )
    lines.append("")

    # 分区与体量统计
    part_stats = [
        ("最新分区", meta.get("latestPartition")),
        ("最新分区行数", meta.get("partition_row_count")),
        ("最新分区大小(B)", meta.get("partition_sizeBytes")),
        ("最新分区文件数", meta.get("partition_file_count")),
        ("最新分区创建时间", meta.get("latestPartitionCreateTime")),
        ("总行数", t.get("rowCount")),
        ("总大小", t.get("sizeFormatted")),
    ]
    part_stats = [(k, v) for k, v in part_stats if v not in (None, "")]
    if part_stats:
        lines.append("## 分区与体量")
        lines.append("")
        lines.append("| 项 | 值 |")
        lines.append("| --- | --- |")
        for k, v in part_stats:
            lines.append(f"| {k} | {_md_escape(v)} |")
        lines.append("")

    # 物理与采集元数据
    phys = [
        ("GUID", meta.get("guid")),
        ("qualifiedName", meta.get("qualifiedName")),
        ("cluster", meta.get("cluster")),
        ("浏览/收藏/点赞", f"{meta.get('view_count', 0)} / {meta.get('favorite_count', 0)} / {meta.get('like_count', 0)}"),
        ("质量报告", meta.get("qualityReportUrl")),
    ]
    phys = [(k, v) for k, v in phys if v not in (None, "")]
    if phys:
        lines.append("## 物理与采集元数据")
        lines.append("")
        lines.append("| 项 | 值 |")
        lines.append("| --- | --- |")
        for k, v in phys:
            lines.append(f"| {k} | {_md_escape(v)} |")
        lines.append("")

    # 血缘:表级上下游(由字段级血缘退化而来)
    lines.append("## 血缘")
    lines.append("")
    up = lineage.upstream(tbl, full) if lineage else []
    down = lineage.downstream(tbl, full) if lineage else []
    if up or down:
        lines.append(f"**上游({len(up)})** — 数据从这些表流入本表:")
        if up:
            for e in up:
                lines.append(f"- [[{e.name}]](字段级边 {e.field_edges})")
        else:
            lines.append("- (无)")
        lines.append("")
        lines.append(f"**下游({len(down)})** — 本表流向这些表:")
        if down:
            for e in down:
                lines.append(f"- [[{e.name}]](字段级边 {e.field_edges})")
        else:
            lines.append("- (无)")
        lines.append("")
        lines.append("> 表级血缘由字段级血缘(SQL 解析)聚合退化而来;库名以血缘库口径为准。")
    elif lineage is None or not lineage:
        # 区分「血缘库不可用/未加载」与「确实没有血缘」——避免误导。
        lines.append("_(血缘库未加载:未配置 LINEAGE_DSN 或连接失败/无数据;请检查配置后重新执行。)_")
    else:
        lines.append("_(血缘库已加载,但未找到本表的上下游;可能尚未被任何已解析 SQL 引用。)_")
    lines.append("")

    body = "\n".join(lines).strip()

    rest = {k: v for k, v in fm.items() if k not in ("type", "title")}
    return ParsedFile(
        rel_path=f"wiki/entities/{full}.md",
        type="entity",
        slug=full,
        title=full,
        body=body,
        frontmatter=rest,
    )


def render_table_pages(
    text: str, source_filename: str, lineage: "TableLineageIndex | None" = None
) -> list[ParsedFile]:
    """把整份表 JSON(可能含多张表)渲染成多页;非表 JSON 返回空列表。"""
    tables = parse_tables_json(text)
    out: list[ParsedFile] = []
    seen: set[str] = set()
    for t in tables:
        if not isinstance(t.get("columns"), list):
            continue
        page = render_table_page(t, source_filename, lineage=lineage)
        if page.slug in seen:  # 同名表去重,保留首次
            continue
        seen.add(page.slug)
        out.append(page)
    return out
