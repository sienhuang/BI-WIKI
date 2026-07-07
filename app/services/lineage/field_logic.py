"""字段级「整条链路 SQL」重建(移植自 MetaWIKI p4_field_logic / lineage.field_logic)。

给定一个字段 `schema.table.column`,从血缘库(Postgres lineage schema 里的完整 JobModel ER 模型:
field / dataset / field_expression / stage / stage_input / stage_join / stage_predicate /
stage_group_by / field_lineage)重建出**最小化的 `WITH … SELECT`**,即"算出该字段的整条链路 SQL",
供指标当参考口径;并顺带给出该字段的跨任务递归血缘。

与 `table_lineage.py`(表级血缘)读同一个库、同一套配置(`build_lineage_dsn()` + `lineage_schema`),
但这里是**按字段**重建口径 SQL,粒度更细。纯逻辑(依赖闭包 + 各 stage 渲染)照搬自 MetaWIKI,
DB 层改成 asyncpg 异步(与本项目其余 lineage 代码一致)。

用法:
    from app.services.lineage import get_field_logic_sql
    res = await get_field_logic_sql("mt_ads.ads_x.active_cnt")
    print(res["sql"])            # 重建出的 WITH … SELECT
    print(res["lineage"])        # 递归血缘 [{depth, target_*, source_*, lineage_type}, ...]
"""

from __future__ import annotations

import json
import logging
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple

from app.services.lineage.table_lineage import build_lineage_dsn

log = logging.getLogger("biwiki.lineage")

TOKEN_RE = re.compile(r"\b([A-Za-z_][A-Za-z0-9_]*)\.([A-Za-z_][A-Za-z0-9_]*)\b")
AS_ALIAS_RE = re.compile(r"\s+AS\s+[A-Za-z_][A-Za-z0-9_]*\s*$", re.IGNORECASE)
# union 分支列占位符:解析器对 UNION 分支列存的是 `UNION_BRANCH_COLUMN[n]`,不是真实列名。
# 渲染时改用字段自身的 field_name(它才是权威列名)。
_UNION_PLACEHOLDER_RE = re.compile(r"UNION_BRANCH_COLUMN\[\d+\]")


def _normalize_sql(sql: str) -> str:
    sql = AS_ALIAS_RE.sub("", sql.strip())
    return " ".join(sql.lower().split())


def _dataset_alias(dataset_name: str) -> str:
    return dataset_name.split(".")[-1]


def _split_ref(ref: str) -> tuple[str, str]:
    """'mt_ads.ads_x.active_cnt' → ('mt_ads.ads_x', 'active_cnt')(表全名, 列名)。

    容错:去掉整体及各段两侧空白(从表格粘贴常带空格,如 'mt_ads. ads_x.col'),
    否则精确匹配 dataset_name 会失配 → 误报「字段不存在」。
    """
    parts = (ref or "").strip().rsplit(".", 1)
    if len(parts) != 2:
        raise ValueError("ref 形如 'schema.table.column'(表全名.列名)")
    table = ".".join(seg.strip() for seg in parts[0].split("."))
    return table, parts[1].strip()


def _as_list(v) -> list:
    """source_field_ids 兼容:asyncpg 可能返回 str(json 文本)或已解码的 list。"""
    if not v:
        return []
    if isinstance(v, (list, tuple)):
        return list(v)
    return json.loads(v)


@dataclass
class FieldMeta:
    field_id: str
    dataset_id: str
    dataset_name: str
    field_name: str
    expression_id: Optional[str]
    stage_id: Optional[str]
    expression_sql: Optional[str]
    source_field_ids: List[str] = field(default_factory=list)


@dataclass
class StageMeta:
    stage_id: str
    stage_name: str
    stage_type: str
    ordinal_no: int
    output_dataset_id: str
    output_dataset_name: str
    inputs: List[dict] = field(default_factory=list)
    joins: List[dict] = field(default_factory=list)
    predicates: List[dict] = field(default_factory=list)
    group_bys: List[dict] = field(default_factory=list)


class FieldLogicExtractor:
    """在一条 asyncpg 连接上重建字段级链路 SQL。DB 读取异步,SQL 组装为纯逻辑。"""

    def __init__(self, conn, schema: str) -> None:
        self.conn = conn
        self.schema = schema

    async def _fetch(self, sql: str, *params) -> List:
        return await self.conn.fetch(sql, *params)

    async def resolve_target_field(self, dataset_name: str, field_name: str) -> dict:
        rows = await self._fetch(
            f"""
            select
              f.field_id, f.dataset_id, d.dataset_name, f.field_name,
              f.expression_id, e.stage_id, e.expression_sql, d.job_id
            from {self.schema}.field f
            join {self.schema}.dataset d on d.dataset_id = f.dataset_id
            left join {self.schema}.field_expression e on e.expression_id = f.expression_id
            where d.dataset_name = $1 and f.field_name = $2
            """,
            dataset_name, field_name,
        )
        if not rows:
            raise ValueError(f"字段不存在于血缘库:{dataset_name}.{field_name}")
        r = rows[0]
        return {
            "field_id": r[0], "dataset_id": r[1], "dataset_name": r[2], "field_name": r[3],
            "expression_id": r[4], "stage_id": r[5], "expression_sql": r[6], "job_id": r[7],
        }

    async def fetch_job_metadata(
        self, job_id: str
    ) -> tuple[Dict[str, FieldMeta], Dict[str, StageMeta], Dict[Tuple[str, str], str]]:
        field_rows = await self._fetch(
            f"""
            select
              f.field_id, f.dataset_id, d.dataset_name, f.field_name,
              f.expression_id, e.stage_id, e.expression_sql, e.source_field_ids
            from {self.schema}.field f
            join {self.schema}.dataset d on d.dataset_id = f.dataset_id
            left join {self.schema}.field_expression e on e.expression_id = f.expression_id
            where d.job_id = $1
               or d.dataset_id in (
                    select distinct si.dataset_id
                    from {self.schema}.stage_input si
                    join {self.schema}.stage s on s.stage_id = si.stage_id
                    where s.job_id = $1
               )
            """,
            job_id,
        )
        fields: Dict[str, FieldMeta] = {}
        field_by_dataset_name: Dict[Tuple[str, str], str] = {}
        for r in field_rows:
            fields[r[0]] = FieldMeta(
                field_id=r[0], dataset_id=r[1], dataset_name=r[2], field_name=r[3],
                expression_id=r[4], stage_id=r[5], expression_sql=r[6],
                source_field_ids=_as_list(r[7]),
            )
            field_by_dataset_name[(r[1], r[3])] = r[0]

        stage_rows = await self._fetch(
            f"""
            select s.stage_id, s.stage_name, s.stage_type, s.ordinal_no,
                   d.dataset_id, d.dataset_name
            from {self.schema}.stage s
            join {self.schema}.dataset d on d.producer_stage_id = s.stage_id
            where s.job_id = $1
            order by s.ordinal_no
            """,
            job_id,
        )
        stages: Dict[str, StageMeta] = {
            r[0]: StageMeta(
                stage_id=r[0], stage_name=r[1], stage_type=r[2], ordinal_no=r[3],
                output_dataset_id=r[4], output_dataset_name=r[5],
            )
            for r in stage_rows
        }

        input_rows = await self._fetch(
            f"""
            select si.stage_id, si.input_order, d.dataset_id, d.dataset_name, d.dataset_type
            from {self.schema}.stage_input si
            join {self.schema}.stage s on s.stage_id = si.stage_id
            join {self.schema}.dataset d on d.dataset_id = si.dataset_id
            where s.job_id = $1
            order by s.ordinal_no, si.input_order
            """,
            job_id,
        )
        for r in input_rows:
            stages[r[0]].inputs.append({
                "input_order": r[1], "dataset_id": r[2], "dataset_name": r[3],
                "dataset_type": r[4], "alias": _dataset_alias(r[3]),
            })

        join_rows = await self._fetch(
            f"""
            select j.stage_id, j.join_type, j.left_dataset_id, ld.dataset_name,
                   j.right_dataset_id, rd.dataset_name, j.condition_sql
            from {self.schema}.stage_join j
            join {self.schema}.stage s on s.stage_id = j.stage_id
            join {self.schema}.dataset ld on ld.dataset_id = j.left_dataset_id
            join {self.schema}.dataset rd on rd.dataset_id = j.right_dataset_id
            where s.job_id = $1
            order by s.ordinal_no, j.join_id
            """,
            job_id,
        )
        for r in join_rows:
            stages[r[0]].joins.append({
                "join_type": r[1], "left_dataset_id": r[2], "left_dataset_name": r[3],
                "right_dataset_id": r[4], "right_dataset_name": r[5], "condition_sql": r[6],
            })

        predicate_rows = await self._fetch(
            f"""
            select p.stage_id, p.predicate_type, p.predicate_sql, p.ordinal_no
            from {self.schema}.stage_predicate p
            join {self.schema}.stage s on s.stage_id = p.stage_id
            where s.job_id = $1
            order by s.ordinal_no, p.ordinal_no
            """,
            job_id,
        )
        for r in predicate_rows:
            stages[r[0]].predicates.append({
                "predicate_type": r[1], "predicate_sql": r[2], "ordinal_no": r[3],
            })

        group_rows = await self._fetch(
            f"""
            select g.stage_id, g.expression_id, g.ordinal_no, e.expression_sql
            from {self.schema}.stage_group_by g
            join {self.schema}.stage s on s.stage_id = g.stage_id
            join {self.schema}.field_expression e on e.expression_id = g.expression_id
            where s.job_id = $1
            order by s.ordinal_no, g.ordinal_no
            """,
            job_id,
        )
        for r in group_rows:
            stages[r[0]].group_bys.append({
                "expression_id": r[1], "ordinal_no": r[2], "expression_sql": r[3],
            })

        return fields, stages, field_by_dataset_name

    async def fetch_recursive_lineage(self, target_field_id: str) -> List[dict]:
        rows = await self._fetch(
            f"""
            with recursive lineage as (
              select 1 as depth, l.target_field_id, l.source_field_id, l.lineage_type
              from {self.schema}.field_lineage l
              where l.target_field_id = $1
              union all
              select lineage.depth + 1, l.target_field_id, l.source_field_id, l.lineage_type
              from {self.schema}.field_lineage l
              join lineage on l.target_field_id = lineage.source_field_id
            )
            select
              lineage.depth,
              lineage.target_field_id, tf.field_name, td.dataset_name, te.expression_sql,
              lineage.source_field_id, sf.field_name, sd.dataset_name, se.expression_sql,
              lineage.lineage_type
            from lineage
            join {self.schema}.field tf on tf.field_id = lineage.target_field_id
            join {self.schema}.dataset td on td.dataset_id = tf.dataset_id
            left join {self.schema}.field_expression te on te.expression_id = tf.expression_id
            join {self.schema}.field sf on sf.field_id = lineage.source_field_id
            join {self.schema}.dataset sd on sd.dataset_id = sf.dataset_id
            left join {self.schema}.field_expression se on se.expression_id = sf.expression_id
            order by lineage.depth, lineage.target_field_id, lineage.source_field_id
            """,
            target_field_id,
        )
        return [
            {
                "depth": r[0],
                "target_field_id": r[1], "target_field_name": r[2],
                "target_dataset_name": r[3], "target_expression_sql": r[4],
                "source_field_id": r[5], "source_field_name": r[6],
                "source_dataset_name": r[7], "source_expression_sql": r[8],
                "lineage_type": r[9],
            }
            for r in rows
        ]

    # ── 以下为纯逻辑(不碰 DB),照搬自 MetaWIKI field_logic ──

    def _groupby_field_ids(self, stage: StageMeta, fields: Dict[str, FieldMeta]) -> Set[str]:
        output_field_ids = {
            f.field_id for f in fields.values() if f.dataset_id == stage.output_dataset_id
        }
        matched: Set[str] = set()
        for group_item in stage.group_bys:
            normalized_group = _normalize_sql(group_item["expression_sql"])
            for field_id in output_field_ids:
                f = fields[field_id]
                if f.expression_id == group_item["expression_id"]:
                    matched.add(field_id)
                    break
                if f.expression_sql and _normalize_sql(f.expression_sql) == normalized_group:
                    matched.add(field_id)
                    break
        return matched

    def _join_condition_field_ids(
        self, stage: StageMeta, included_dataset_ids: Set[str],
        field_by_dataset_name: Dict[Tuple[str, str], str],
    ) -> Set[str]:
        alias_to_dataset = {item["alias"]: item["dataset_id"] for item in stage.inputs}
        required: Set[str] = set()
        for join in stage.joins:
            if join["right_dataset_id"] not in included_dataset_ids:
                continue
            for alias, field_name in TOKEN_RE.findall(join["condition_sql"]):
                dataset_id = alias_to_dataset.get(alias)
                if dataset_id and dataset_id in {join["left_dataset_id"], join["right_dataset_id"]}:
                    fid = field_by_dataset_name.get((dataset_id, field_name))
                    if fid:
                        required.add(fid)
        return required

    def _required_field_closure(
        self, target_field_id: str, fields: Dict[str, FieldMeta],
        stages: Dict[str, StageMeta], field_by_dataset_name: Dict[Tuple[str, str], str],
    ) -> Set[str]:
        required_fields: Set[str] = {target_field_id}
        changed = True
        while changed:
            changed = False
            stage_to_required_output_fields: Dict[str, Set[str]] = {}
            for field_id in list(required_fields):
                f = fields.get(field_id)
                if not f or not f.stage_id:
                    continue
                stage = stages[f.stage_id]
                stage_to_required_output_fields.setdefault(stage.stage_id, set()).add(field_id)

                for source_field_id in f.source_field_ids:
                    if source_field_id not in required_fields:
                        required_fields.add(source_field_id)
                        changed = True

                for group_field_id in self._groupby_field_ids(stage, fields):
                    if group_field_id not in required_fields:
                        required_fields.add(group_field_id)
                        changed = True

                sibling_fields = [
                    c for c in fields.values()
                    if c.dataset_id == f.dataset_id
                    and c.field_id not in required_fields
                    and c.source_field_ids
                    and all(s in required_fields for s in c.source_field_ids)
                ]
                for sibling in sibling_fields:
                    required_fields.add(sibling.field_id)
                    changed = True

            for stage_id, output_field_ids in stage_to_required_output_fields.items():
                stage = stages[stage_id]
                included_input_datasets = {
                    fields[source_field_id].dataset_id
                    for fid in output_field_ids
                    for source_field_id in fields[fid].source_field_ids
                    if source_field_id in fields
                }
                for join in stage.joins:
                    if join["right_dataset_id"] in included_input_datasets:
                        included_input_datasets.add(join["left_dataset_id"])
                        included_input_datasets.add(join["right_dataset_id"])
                for join_field_id in self._join_condition_field_ids(
                    stage, included_input_datasets, field_by_dataset_name
                ):
                    if join_field_id not in required_fields:
                        required_fields.add(join_field_id)
                        changed = True
        return required_fields

    def _stage_required_inputs(
        self, stage: StageMeta, required_output_fields: List[FieldMeta],
        fields: Dict[str, FieldMeta],
    ) -> Set[str]:
        dataset_ids = {
            fields[source_field_id].dataset_id
            for f in required_output_fields
            for source_field_id in f.source_field_ids
            if source_field_id in fields
        }
        for join in stage.joins:
            if join["right_dataset_id"] in dataset_ids:
                dataset_ids.add(join["left_dataset_id"])
                dataset_ids.add(join["right_dataset_id"])
        if not dataset_ids and stage.inputs:
            dataset_ids.add(stage.inputs[0]["dataset_id"])
        return dataset_ids

    def _render_relation(self, dataset_id: str, dataset_name: str, alias_override: str | None = None) -> str:
        base = _dataset_alias(dataset_name)
        alias = alias_override or base
        if dataset_id.startswith("table."):
            return f"{dataset_name} AS {alias}"
        # CTE / 子查询:关系名即其 CTE 名;仅当需对齐 join 条件里的原别名时补 AS。
        return f"{base} AS {alias}" if alias_override and alias_override != base else base

    def _col_expr(self, f: FieldMeta) -> str:
        """输出列的 SELECT 片段:union 分支列占位符 → 回退真实 field_name。"""
        expr = (f.expression_sql or "").strip()
        if not expr or _UNION_PLACEHOLDER_RE.search(expr):
            return f.field_name
        return expr

    def _render_stage_sql(
        self, stage: StageMeta, required_fields: Set[str], fields: Dict[str, FieldMeta],
    ) -> Optional[str]:
        output_fields = [
            f for f in fields.values()
            if f.dataset_id == stage.output_dataset_id and f.field_id in required_fields
        ]
        if not output_fields:
            return None

        input_dataset_ids = self._stage_required_inputs(stage, output_fields, fields)
        inputs = [item for item in stage.inputs if item["dataset_id"] in input_dataset_ids]
        if not inputs:
            return None

        joins = [item for item in stage.joins if item["right_dataset_id"] in input_dataset_ids]
        select_sql = ",\n        ".join(
            self._col_expr(f) for f in sorted(output_fields, key=lambda item: item.field_name)
        )
        base_input = inputs[0]
        # 别名对齐:join 条件里保留的是原 SQL 别名(如 t0),而 base 数据集被改名(如 t_dim)。
        # 有界修复——当 base 未被任何 join 条件引用、且恰好剩一个对不上的别名时,把 base 对齐过去。
        base_alias = _dataset_alias(base_input["dataset_name"])
        cond_aliases = {a for j in joins for a, _c in TOKEN_RE.findall(j["condition_sql"])}
        right_aliases = {_dataset_alias(j["right_dataset_name"]) for j in joins}
        unmatched = cond_aliases - right_aliases - {base_alias}
        base_override = next(iter(unmatched)) if len(unmatched) == 1 and base_alias not in cond_aliases else None
        lines = [
            f"{_dataset_alias(stage.output_dataset_name)} AS (",
            "    SELECT",
            f"        {select_sql}",
            f"    FROM {self._render_relation(base_input['dataset_id'], base_input['dataset_name'], base_override)}",
        ]
        for join in joins:
            lines.append(
                f"    {join['join_type'].upper()} "
                f"{self._render_relation(join['right_dataset_id'], join['right_dataset_name'])}"
            )
            lines.append(f"        ON {join['condition_sql']}")

        where_predicates = [
            item["predicate_sql"] for item in stage.predicates if item["predicate_type"] == "where"
        ]
        if where_predicates:
            lines.append(f"    WHERE {' AND '.join(where_predicates)}")

        if stage.group_bys:
            # GROUP BY 项不能带 select 别名(部分 expression_sql 存的是 "expr AS alias"),渲染前剥掉尾部 AS。
            group_sql = ", ".join(
                AS_ALIAS_RE.sub("", item["expression_sql"].strip()) for item in stage.group_bys
            )
            lines.append(f"    GROUP BY {group_sql}")

        lines.append(")")
        return "\n".join(lines)

    async def build_candidate_sql(self, target_field_id: str, job_id: str) -> tuple[List[dict], str]:
        """重建目标字段的整条链路 SQL,返回 (递归血缘, WITH…SELECT 文本)。"""
        fields, stages, field_by_dataset_name = await self.fetch_job_metadata(job_id)
        required_fields = self._required_field_closure(
            target_field_id, fields, stages, field_by_dataset_name
        )
        lineage = await self.fetch_recursive_lineage(target_field_id)

        stage_sqls: List[str] = []
        for stage in sorted(stages.values(), key=lambda item: item.ordinal_no):
            sql = self._render_stage_sql(stage, required_fields, fields)
            if sql:
                stage_sqls.append(sql)

        target_field = fields[target_field_id]
        target_alias = _dataset_alias(target_field.dataset_name)
        # 最外层只投影目标字段;维度/兄弟聚合列仍保留在各 CTE 内部(final stage 的 GROUP BY 需要它们)。
        final_select = f"{target_alias}.{target_field.field_name}"
        sql = "WITH\n" + ",\n".join(stage_sqls) + f"\nSELECT\n    {final_select}\nFROM {target_alias};"
        return lineage, sql


# ── 模块级便捷入口(自管理连接;与 table_lineage.py 同库同配置)──

def _resolve_dsn_schema(dsn: str | None, schema: str | None) -> tuple[str, str]:
    from app.config import get_settings

    dsn = dsn or build_lineage_dsn()
    if not dsn:
        raise RuntimeError("字段级血缘未启用:未配置 LINEAGE_DSN(且无 BIRAG_PG_* 兜底)。")
    schema = schema or (get_settings().lineage_schema or "lineage")
    return dsn, schema


async def get_field_logic_sql(ref: str, *, dsn: str | None = None, schema: str | None = None) -> dict:
    """某字段的"整条链路 SQL" + 递归血缘。ref = 'schema.table.column'。

    返回 {"target": {...}, "lineage": [...], "sql": "WITH … SELECT …"}。
    未配置血缘库 → RuntimeError;字段不存在 → ValueError。
    """
    import asyncpg

    dataset_name, field_name = _split_ref(ref)
    dsn, schema = _resolve_dsn_schema(dsn, schema)
    conn = await asyncpg.connect(dsn)
    try:
        ex = FieldLogicExtractor(conn, schema)
        target = await ex.resolve_target_field(dataset_name, field_name)
        lineage, sql = await ex.build_candidate_sql(target["field_id"], target["job_id"])
        return {"target": target, "lineage": lineage, "sql": sql}
    finally:
        await conn.close()


async def get_recursive_lineage(ref: str, *, dsn: str | None = None, schema: str | None = None) -> list[dict]:
    """某字段的跨任务递归血缘(不重建 SQL)。ref = 'schema.table.column'。"""
    import asyncpg

    dataset_name, field_name = _split_ref(ref)
    dsn, schema = _resolve_dsn_schema(dsn, schema)
    conn = await asyncpg.connect(dsn)
    try:
        ex = FieldLogicExtractor(conn, schema)
        target = await ex.resolve_target_field(dataset_name, field_name)
        return await ex.fetch_recursive_lineage(target["field_id"])
    finally:
        await conn.close()
