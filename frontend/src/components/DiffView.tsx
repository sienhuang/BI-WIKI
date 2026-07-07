import { useMemo, useState } from "react"
import { Checkbox, Empty, Space, Tag } from "antd"
import { diffLines, diffStats, type DiffRow } from "../utils/diff"

/** 历史版本(old)与当前版本(new)的行级 diff 展示。 */
export function DiffView({ oldText, newText }: { oldText: string; newText: string }) {
  const [onlyChanged, setOnlyChanged] = useState(false)
  const rows = useMemo(() => diffLines(oldText, newText), [oldText, newText])
  const { adds, dels } = useMemo(() => diffStats(rows), [rows])

  if (adds === 0 && dels === 0) {
    return <Empty description="与当前版本内容一致,没有差异" style={{ padding: 24 }} />
  }

  const shown = onlyChanged ? rows.filter((r) => r.type !== "eq") : rows

  return (
    <div>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 8 }}>
        <Space size={6}>
          <Tag color="green">+{adds}</Tag>
          <Tag color="red">−{dels}</Tag>
          <span className="muted" style={{ fontSize: 12 }}>左侧行号:旧 / 新</span>
        </Space>
        <Checkbox checked={onlyChanged} onChange={(e) => setOnlyChanged(e.target.checked)}>
          仅显示变更
        </Checkbox>
      </div>
      <div
        style={{
          fontFamily: "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace",
          fontSize: 12.5,
          lineHeight: 1.6,
          border: "1px solid #eee",
          borderRadius: 8,
          maxHeight: "60vh",
          overflow: "auto",
          background: "#fafafa",
        }}
      >
        {shown.map((r, idx) => (
          <DiffLine key={idx} row={r} />
        ))}
      </div>
    </div>
  )
}

function DiffLine({ row }: { row: DiffRow }) {
  const bg = row.type === "add" ? "#e6ffec" : row.type === "del" ? "#ffebe9" : "transparent"
  const sign = row.type === "add" ? "+" : row.type === "del" ? "−" : " "
  const signColor = row.type === "add" ? "#1a7f37" : row.type === "del" ? "#cf222e" : "#bbb"
  return (
    <div style={{ display: "flex", background: bg }}>
      <span style={gutter}>{row.oldNo ?? ""}</span>
      <span style={gutter}>{row.newNo ?? ""}</span>
      <span style={{ width: 16, textAlign: "center", color: signColor, userSelect: "none", flexShrink: 0 }}>
        {sign}
      </span>
      <span style={{ whiteSpace: "pre-wrap", wordBreak: "break-word", flex: 1, paddingRight: 8 }}>
        {row.text || " "}
      </span>
    </div>
  )
}

const gutter: React.CSSProperties = {
  width: 40,
  flexShrink: 0,
  textAlign: "right",
  paddingRight: 8,
  color: "#aaa",
  userSelect: "none",
}
