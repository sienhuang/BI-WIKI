// Unicode 友好的 slug:保留中英文/数字,其余转连字符。CJK 标题不会塌成空串。
export function slugify(s: string): string {
  const out = (s || "")
    .trim()
    .toLowerCase()
    .replace(/[^\p{L}\p{N}]+/gu, "-") // 非「字母/数字」(含 CJK)→ 连字符
    .replace(/^-+|-+$/g, "")
    .slice(0, 60)
  return out || "untitled"
}

// 紧凑时间戳后缀 YYYYMMDD-HHMMSS,保证同一天多次保存的 slug 不冲突。
export function timestampSuffix(d: Date = new Date()): string {
  const p = (n: number) => String(n).padStart(2, "0")
  return (
    `${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}` +
    `-${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}`
  )
}

// 从一段 markdown 取标题:首个非空行,去掉前导 # 与空白,截断到 maxLen。
export function titleFromContent(content: string, maxLen = 60): string {
  const firstLine = (content || "")
    .split("\n")
    .map((l) => l.trim())
    .find((l) => l.length > 0)
  const t = (firstLine || "").replace(/^#+\s*/, "").trim()
  return t.slice(0, maxLen) || "对话保存"
}

// 清洗对话正文:剥掉隐藏的 sources 注释与 think/thinking 思维块。
export function cleanChatContent(content: string): string {
  return (content || "")
    .replace(/<!--\s*sources:[\s\S]*?-->/gi, "")
    .replace(/<think(?:ing)?>[\s\S]*?<\/think(?:ing)?>/gi, "")
    .replace(/<think(?:ing)?>[\s\S]*$/gi, "")
    .trim()
}
