#!/bin/zsh
# 逐步把源目录的 md 文档移动到目标目录:每 2 分钟移动 20 个,
# 避免目标侧自动扫描程序一次性面对过多新文件而层序爆炸。
SRC="/Users/huangsien/PycharmProjects/MetaWIKI/metawiki/data/tables"
DST="/Users/huangsien/PycharmProjects/BI-WIKI/wiki_test/test"
LOG="/Users/huangsien/PycharmProjects/BI-WIKI/wiki_test/_migrate_md.log"
BATCH=20
INTERVAL=120

mkdir -p "$DST"
batch_no=0
while true; do
  files=("${(@f)$(ls -1 "$SRC"/*.md 2>/dev/null | head -n $BATCH)}")
  files=(${files:#})
  if (( ${#files} == 0 )); then
    echo "$(date '+%F %T') 全部移动完成,退出。" >> "$LOG"
    break
  fi
  batch_no=$((batch_no+1))
  for f in $files; do
    mv "$f" "$DST"/
  done
  remaining=$(ls -1 "$SRC"/*.md 2>/dev/null | wc -l | tr -d ' ')
  echo "$(date '+%F %T') 第 ${batch_no} 批移动 ${#files} 个,剩余 ${remaining} 个。" >> "$LOG"
  if (( remaining == 0 )); then
    echo "$(date '+%F %T') 全部移动完成,退出。" >> "$LOG"
    break
  fi
  sleep $INTERVAL
done
