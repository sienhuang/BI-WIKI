#!/usr/bin/env bash
# 从 DB.txt 逐行读取 database 名字，逐个取该库里的表，写入输出文件（ClickHouse）。
#
# DB.txt 格式：一行一个库名，空行和以 # 开头的行会被忽略。例如：
#   # 核心业务库
#   ods
#   dwd
#   dws
#
# 用法:
#   ./list_db_tables.sh                          # 读 DB.txt，结果写 tables.txt
#   ./list_db_tables.sh /path/to/DB.txt out.txt  # 指定输入/输出文件
#   WITH_ROWS=1 ./list_db_tables.sh              # 每行末尾附行数（取自 system.tables，很轻量）
#
# 输出格式：一行一条 `库名.表名`（WITH_ROWS=1 时再加一列制表符分隔的行数）。
#
# 连接参数通过环境变量提供；CH_PASSWORD 必填:
#   CH_CONTAINER / CH_PASSWORD / CH_HOST / CH_PORT

set -euo pipefail

DBFILE="${1:-DB.txt}"
OUTFILE="${2:-tables.txt}"
CONTAINER="${CH_CONTAINER:-ch-new-m1}"
PASSWORD="${CH_PASSWORD:?错误: 必须通过 CH_PASSWORD 提供 ClickHouse 密码}"
HOST="${CH_HOST:-127.0.0.1}"
PORT="${CH_PORT:-19000}"
WITH_ROWS="${WITH_ROWS:-0}"       # 1=顺带写入行数

[ -f "$DBFILE" ] || { echo "错误: 找不到库名文件: $DBFILE" >&2; exit 1; }

# 封装一条查询。关键：query 用 -q 传参，不需要 stdin，
# 所以既不用 -i 也不用 -t，并把 stdin 接到 /dev/null，
# 否则 docker 会把外层 while 循环正在读的 DB.txt 剩余行当成自己的输入吃掉，
# 导致循环只跑第一个库就结束。
ch() {
    docker exec "$CONTAINER" clickhouse-client -mn \
        --password="$PASSWORD" -h "$HOST" --port "$PORT" -q "$1" < /dev/null
}

# 清空/新建输出文件
: > "$OUTFILE"
total_db=0
total_tbl=0

# 逐行读 DB.txt：跳过空行 / # 注释 / 去掉首尾空白与 \r（防 Windows 换行）
# 进度信息打到屏幕（stderr），表名写进文件（$OUTFILE），互不干扰。
while IFS= read -r line || [ -n "$line" ]; do
    db="$(echo "$line" | tr -d '\r' | sed 's/^[[:space:]]*//; s/[[:space:]]*$//')"
    [ -z "$db" ] && continue
    case "$db" in \#*) continue ;; esac

    total_db=$((total_db + 1))
    echo ">> 处理库: $db" >&2

    if [ "$WITH_ROWS" = "1" ]; then
        rows=$(ch "SELECT name || '\t' || toString(total_rows) FROM system.tables WHERE database='$db' ORDER BY name" 2>/dev/null) \
            || { echo "   查询失败：库不存在或连接异常" >&2; continue; }
        [ -z "$rows" ] && { echo "   (无表或库不存在)" >&2; continue; }
        while IFS=$'\t' read -r t n; do
            printf "%s.%s\t%s\n" "$db" "$t" "$n" >> "$OUTFILE"
            total_tbl=$((total_tbl + 1))
        done <<< "$rows"
    else
        tables=$(ch "SHOW TABLES FROM \`$db\`" 2>/dev/null) \
            || { echo "   查询失败：库不存在或连接异常" >&2; continue; }
        [ -z "$tables" ] && { echo "   (无表)" >&2; continue; }
        while IFS= read -r t; do
            printf "%s.%s\n" "$db" "$t" >> "$OUTFILE"
            total_tbl=$((total_tbl + 1))
        done <<< "$tables"
    fi
done < "$DBFILE"

echo "==============================================" >&2
echo "完成：共 $total_db 个库，$total_tbl 张表 → 已写入 $OUTFILE" >&2
