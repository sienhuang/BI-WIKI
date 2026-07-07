import { useEffect, useRef, useState } from "react"
import * as echarts from "echarts"
import { Empty, List, Tag, Spin, message } from "antd"
import { api } from "../api/client"
import type { GraphData, RelatedPage } from "../api/types"
import { useStore } from "../store"

const TYPE_COLOR: Record<string, string> = {
  entity: "#178FFF",
  concept: "#7683FF",
  source: "#55A936",
  query: "#F28C2C",
  synthesis: "#FF868E",
  comparison: "#58C69E",
}

export default function Graph() {
  const { projectId } = useStore()
  const ref = useRef<HTMLDivElement>(null)
  const chartRef = useRef<echarts.ECharts>()
  const [data, setData] = useState<GraphData | null>(null)
  const [loading, setLoading] = useState(false)
  const [focus, setFocus] = useState<string | null>(null)
  const [related, setRelated] = useState<RelatedPage[]>([])

  useEffect(() => {
    if (!projectId) return
    setLoading(true)
    api.graph(projectId).then(setData).catch((e) => message.error(String(e))).finally(() => setLoading(false))
  }, [projectId])

  useEffect(() => {
    if (!ref.current || !data) return
    const chart = echarts.init(ref.current)
    chartRef.current = chart
    const types = Array.from(new Set(data.nodes.map((n) => n.type)))
    chart.setOption({
      tooltip: { formatter: (p: any) => (p.dataType === "node" ? `${p.data.title}` : "") },
      legend: [{ data: types, top: 8 }],
      series: [
        {
          type: "graph",
          layout: "force",
          roam: true,
          draggable: true,
          label: { show: true, position: "right", fontSize: 11 },
          force: { repulsion: 160, edgeLength: 90, gravity: 0.05 },
          categories: types.map((t) => ({ name: t, itemStyle: { color: TYPE_COLOR[t] ?? "#A5A5A5" } })),
          data: data.nodes.map((n) => ({
            id: n.slug,
            name: n.slug,
            title: n.title,
            symbolSize: 14 + n.link_count * 4,
            category: types.indexOf(n.type),
          })),
          edges: data.edges.map((e) => ({ source: e.source, target: e.target })),
          lineStyle: { color: "#ccc", curveness: 0.1 },
        },
      ],
    })
    chart.on("click", (p: any) => {
      if (p.dataType === "node") {
        setFocus(p.data.title)
        api.related(projectId!, p.data.id, 10).then(setRelated).catch(() => setRelated([]))
      }
    })
    const onResize = () => chart.resize()
    window.addEventListener("resize", onResize)
    return () => {
      window.removeEventListener("resize", onResize)
      chart.dispose()
    }
  }, [data, projectId])

  return (
    <div style={{ display: "flex", gap: 16 }}>
      <div className="page-card" style={{ flex: 1, position: "relative" }}>
        <h2 style={{ marginTop: 0 }}>知识图谱</h2>
        {loading && <Spin style={{ position: "absolute", top: "50%", left: "50%" }} />}
        {data && data.nodes.length === 0 && !loading ? (
          <Empty description="还没有图谱数据,先导入并生成一些页(M7 之后的 ingest 才建边)" style={{ marginTop: 120 }} />
        ) : (
          <div ref={ref} style={{ width: "100%", height: "calc(100vh - 200px)" }} />
        )}
      </div>

      <div className="page-card" style={{ width: 300, minWidth: 300 }}>
        <h3 style={{ marginTop: 0 }}>关联推荐</h3>
        {focus ? (
          <>
            <p className="muted">焦点:{focus}</p>
            <List
              size="small"
              dataSource={related}
              locale={{ emptyText: "无关联" }}
              renderItem={(r) => (
                <List.Item>
                  <div>
                    <Tag color={TYPE_COLOR[r.type] ? undefined : "default"}>{r.type}</Tag>
                    {r.title} <span className="muted">· {r.score}</span>
                    <div style={{ marginTop: 4 }}>
                      {Object.keys(r.signals).map((s) => (
                        <Tag key={s} bordered={false} style={{ fontSize: 11 }}>{s}</Tag>
                      ))}
                    </div>
                  </div>
                </List.Item>
              )}
            />
          </>
        ) : (
          <p className="muted">点击图中任一节点,查看它的 4 信号关联(直接链接 / 共享来源 / 共同邻居 / 同类型)。</p>
        )}
      </div>
    </div>
  )
}
