#!/usr/bin/env bash
# 统计一段时间内每张表被 INSERT / SELECT 的次数（ClickHouse query_log）。
#
# 思路：不解析 SQL 文本。ClickHouse 执行时已把语句类型记在 query_kind、
# 把访问的全限定表名记在 tables(Array) 里，直接聚合这两个字段即可，
# 对反引号 `db`.`tbl`、JOIN、子查询、多行 SQL 全部天然正确。
#
# 按天执行：每天跑一条查询(只扫当天分区)，避免一次扫全区间拖垮 query_log。
#
# 用法:
#   ./query_log_table_stats.sh 2026-01-14 2026-01-21           # [起, 止) 左闭右开，逐天
#   ./query_log_table_stats.sh 2026-01-14 2026-01-21 out.tsv   # 指定输出文件
#
# 产出两个文件:
#   <out>            —— 全区间汇总: 表名 \t insert 次数 \t select 次数(按总次数降序)
#   <out>.daily.tsv  —— 逐天明细:   日期 \t 表名 \t insert \t select
#
# 连接参数通过环境变量提供；CH_PASSWORD 必填:
#   CH_CONTAINER / CH_PASSWORD / CH_HOST / CH_PORT
#   QLOG_TABLE     query_log 表名，默认 system.query_log(若你有集群合并表就改这里)

set -euo pipefail

START="${1:-}"
END="${2:-}"
OUTFILE="${3:-table_stats.tsv}"
DAILY="${OUTFILE}.daily.tsv"

CONTAINER="${CH_CONTAINER:-ch-new-m1}"
PASSWORD="${CH_PASSWORD:?错误: 必须通过 CH_PASSWORD 提供 ClickHouse 密码}"
HOST="${CH_HOST:-127.0.0.1}"
PORT="${CH_PORT:-19000}"
QLOG_TABLE="${QLOG_TABLE:-system.query_log}"

[ -n "$START" ] && [ -n "$END" ] || {
    echo "用法: $0 <起始日 YYYY-MM-DD> <结束日 YYYY-MM-DD，不含> [输出文件]" >&2
    echo "例:   $0 2026-01-14 2026-01-21" >&2
    exit 1
}

# 跨平台「下一天」：优先 GNU date(Linux)，回退 BSD date(macOS)
next_day() {
    date -d "$1 +1 day" +%F 2>/dev/null || date -j -v+1d -f "%Y-%m-%d" "$1" +%F
}

ch() {
    docker exec "$CONTAINER" clickhouse-client -mn \
        --password="$PASSWORD" -h "$HOST" --port "$PORT" -q "$1" < /dev/null
}

: > "$DAILY"

cur="$START"
days=0
while [ "$cur" '<' "$END" ]; do
    nxt="$(next_day "$cur")"
    days=$((days + 1))
    echo ">> 统计 $cur (event_time ∈ [$cur 00:00:00, $nxt 00:00:00))" >&2

    # 一天一条聚合查询：展开 tables 数组 → 按表统计 insert/select 次数
    # type='QueryFinish' 保证每条查询只算一次(否则 QueryStart 会重复计)
    # is_initial_query=1 避免集群下同一逻辑查询在多个分片重复计数
    sql="SELECT
            toDate(event_time) AS day,
            arrayJoin(tables)  AS tbl,
            countIf(query_kind = 'Insert') AS ins,
            countIf(query_kind = 'Select') AS sel
         FROM ${QLOG_TABLE}
         WHERE event_time >= '${cur} 00:00:00'
           AND event_time <  '${nxt} 00:00:00'
           AND type = 'QueryFinish'
           AND is_initial_query = 1
           AND query_kind IN ('Select','Insert')
           AND notEmpty(tables)
         GROUP BY day, tbl
         ORDER BY tbl
         FORMAT TabSeparated"

    if ! out="$(ch "$sql" 2>/dev/null)"; then
        echo "   查询失败(连接异常或表不存在)，跳过该天" >&2
    elif [ -n "$out" ]; then
        printf '%s\n' "$out" >> "$DAILY"
    fi

    cur="$nxt"
done

# 全区间汇总：按表把每天的 insert/select 累加，按总次数降序
{
    printf 'table\tinsert_count\tselect_count\n'
    awk -F'\t' '
        { ins[$2] += $3; sel[$2] += $4 }
        END { for (t in ins) printf "%s\t%d\t%d\n", t, ins[t], sel[t] }
    ' "$DAILY" | sort -t$'\t' -k2,2nr -k3,3nr
} > "$OUTFILE"

n_tbl=$(($(wc -l < "$OUTFILE") - 1))
echo "==============================================" >&2
echo "完成：$days 天，$n_tbl 张表" >&2
echo "  汇总  → $OUTFILE" >&2
echo "  明细  → $DAILY" >&2
