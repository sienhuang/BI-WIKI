import { Empty } from "antd"

export default function Placeholder({ title }: { title: string }) {
  return (
    <div className="page-card">
      <h2>{title}</h2>
      <Empty description={`${title} 页面将在 M9-2 接入`} style={{ marginTop: 80 }} />
    </div>
  )
}
