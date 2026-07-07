// 轻量行级 diff(LCS),零依赖。用于历史版本与当前版本的对比展示。

export type DiffRow = {
  type: "eq" | "add" | "del"
  text: string
  oldNo?: number // 旧版本行号(del/eq 有)
  newNo?: number // 新版本行号(add/eq 有)
}

/**
 * 对 old/new 两段文本做行级最长公共子序列 diff。
 * 返回按阅读顺序排好的行:eq=未变,del=旧有新无(删除),add=旧无新有(新增)。
 */
export function diffLines(oldText: string, newText: string): DiffRow[] {
  const a = (oldText ?? "").split("\n")
  const b = (newText ?? "").split("\n")
  const n = a.length
  const m = b.length

  // dp[i][j] = a[i:] 与 b[j:] 的 LCS 长度
  const dp: number[][] = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0))
  for (let i = n - 1; i >= 0; i--) {
    for (let j = m - 1; j >= 0; j--) {
      dp[i][j] = a[i] === b[j] ? dp[i + 1][j + 1] + 1 : Math.max(dp[i + 1][j], dp[i][j + 1])
    }
  }

  const rows: DiffRow[] = []
  let i = 0
  let j = 0
  while (i < n && j < m) {
    if (a[i] === b[j]) {
      rows.push({ type: "eq", text: a[i], oldNo: i + 1, newNo: j + 1 })
      i++
      j++
    } else if (dp[i + 1][j] >= dp[i][j + 1]) {
      rows.push({ type: "del", text: a[i], oldNo: i + 1 })
      i++
    } else {
      rows.push({ type: "add", text: b[j], newNo: j + 1 })
      j++
    }
  }
  while (i < n) rows.push({ type: "del", text: a[i], oldNo: ++i })
  while (j < m) rows.push({ type: "add", text: b[j], newNo: ++j })
  return rows
}

export function diffStats(rows: DiffRow[]): { adds: number; dels: number } {
  let adds = 0
  let dels = 0
  for (const r of rows) {
    if (r.type === "add") adds++
    else if (r.type === "del") dels++
  }
  return { adds, dels }
}
