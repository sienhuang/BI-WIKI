import { useState } from "react"
import { Input, Tag, message, Segmented, Empty, Spin, Table, Alert, Button } from "antd"
import { ArrowUpOutlined, ArrowDownOutlined, ReloadOutlined } from "@ant-design/icons"
import { api } from "../api/client"
import type { TableLineageResult, FieldLineageResult, RecursiveLineageRow } from "../api/types"
import { useStore } from "../store"

type Mode = "表级血缘" | "字段级血缘"

export default function Lineage() {
  const { projectId } = useStore()
  const [mode, setMode] = useState<Mode>("表级血缘")

  return (
    <div className="page-card">
      <h2>血缘查询</h2>
      <Segmented
        options={["表级血缘", "字段级血缘"]}
        value={mode}
        onChange={(v) => setMode(v as Mode)}
        style={{ marginBottom: 16 }}
      />
      {!projectId ? (
        <Empty description="请先在左上角选择一个项目" />
      ) : mode === "表级血缘" ? (
        <TablePane projectId={projectId} />
      ) : (
        <FieldPane projectId={projectId} />
      )}
    </div>
  )
}

// ── 表级:输入表名 → 上/下游表 ──
function TablePane({ projectId }: { projectId: string }) {
  const [data, setData] = useState<TableLineageResult | null>(null)
  const [loading, setLoading] = useState(false)
  const [lastName, setLastName] = useState("")

  const run = async (name: string, refresh = false) => {
    if (!name.trim()) return
    setLoading(true)
    setLastName(name.trim())
    try {
      setData(await api.tableLineage(projectId, name.trim(), refresh))
    } catch (e) {
      message.error(String(e))
    } finally {
      setLoading(false)
    }
  }

  return (
    <>
      <Input.Search
        size="large"
        placeholder="输入表名,如 ml_ods.gameserver_login 或 gameserver_login"
        enterButton="查血缘"
        loading={loading}
        onSearch={(v) => run(v)}
        style={{ maxWidth: 640 }}
      />
      {loading ? (
        <div style={{ marginTop: 24 }}><Spin /></div>
      ) : !data ? (
        <Empty style={{ marginTop: 24 }} description="输入表名查询上下游血缘" />
      ) : !data.enabled ? (
        <Alert style={{ marginTop: 16 }} type="warning" showIcon message="血缘库未配置或不可用" />
      ) : (
        <div style={{ marginTop: 16 }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 12 }}>
            <b>{data.table}</b>
            <Button size="small" icon={<ReloadOutlined />} loading={loading} onClick={() => run(lastName, true)}>
              刷新血缘库
            </Button>
          </div>
          <div style={{ display: "flex", gap: 32, flexWrap: "wrap" }}>
            <div style={{ minWidth: 300, flex: 1 }}>
              <div style={{ marginBottom: 8, fontWeight: 500 }}>
                <ArrowUpOutlined style={{ color: "#1677ff" }} /> 上游(流入 · {data.upstream.length})
              </div>
              {data.upstream.length === 0 ? (
                <span className="muted">无上游</span>
              ) : data.upstream.map((e) => (
                <Tag key={e.name} color="blue" style={{ marginBottom: 6 }}>
                  {e.name}<span style={{ opacity: 0.6 }}> · {e.field_edges}</span>
                </Tag>
              ))}
            </div>
            <div style={{ minWidth: 300, flex: 1 }}>
              <div style={{ marginBottom: 8, fontWeight: 500 }}>
                <ArrowDownOutlined style={{ color: "#52c41a" }} /> 下游(流向 · {data.downstream.length})
              </div>
              {data.downstream.length === 0 ? (
                <span className="muted">无下游</span>
              ) : data.downstream.map((e) => (
                <Tag key={e.name} color="green" style={{ marginBottom: 6 }}>
                  {e.name}<span style={{ opacity: 0.6 }}> · {e.field_edges}</span>
                </Tag>
              ))}
            </div>
          </div>
          <div className="muted" style={{ marginTop: 12, fontSize: 12 }}>
            标签后数字 = 聚合的字段级边数(关系强度参考)
          </div>
        </div>
      )}
    </>
  )
}

// ── 字段级:输入 schema.table.column → 链路 SQL + 递归血缘 ──
function FieldPane({ projectId }: { projectId: string }) {
  const [field, setField] = useState<FieldLineageResult | null>(null)
  const [recur, setRecur] = useState<RecursiveLineageRow[]>([])
  const [loading, setLoading] = useState(false)

  const run = async (ref: string) => {
    if (!ref.trim()) return
    setLoading(true)
    try {
      const [f, r] = await Promise.all([
        api.fieldLineage(projectId, ref.trim()),
        api.fieldLineageRecursive(projectId, ref.trim()),
      ])
      setField(f)
      setRecur(r)
    } catch (e) {
      message.error(String(e))
      setField(null)
      setRecur([])
    } finally {
      setLoading(false)
    }
  }

  return (
    <>
      <Input.Search
        size="large"
        placeholder="输入 库.表.列,如 ml_ods.gameserver_login.uid"
        enterButton="查字段血缘"
        loading={loading}
        onSearch={run}
        style={{ maxWidth: 640 }}
      />
      {loading ? (
        <div style={{ marginTop: 24 }}><Spin /></div>
      ) : !field ? (
        <Empty style={{ marginTop: 24 }} description="输入「库.表.列」查询字段的链路 SQL 与递归血缘" />
      ) : !field.enabled ? (
        <Alert style={{ marginTop: 16 }} type="warning" showIcon message={field.error || "血缘库未配置或不可用"} />
      ) : (
        <div style={{ marginTop: 16 }}>
          <div style={{ marginBottom: 8, fontWeight: 500 }}>该字段的整条链路 SQL</div>
          <Input.TextArea
            value={field.sql || "(无)"}
            readOnly
            autoSize={{ minRows: 4, maxRows: 20 }}
            style={{ fontFamily: "monospace", fontSize: 12 }}
          />
          <div style={{ marginTop: 20, marginBottom: 8, fontWeight: 500 }}>
            跨任务递归血缘({recur.length} 条)
          </div>
          <Table<RecursiveLineageRow>
            size="small"
            rowKey={(_, i) => String(i)}
            dataSource={recur}
            pagination={false}
            locale={{ emptyText: "无递归血缘" }}
            columns={[
              { title: "深度", dataIndex: "depth", width: 60 },
              {
                title: "目标字段",
                render: (_, r) => `${r.target_dataset_name}.${r.target_field_name}`,
              },
              { title: "←", width: 40, align: "center", render: () => "←" },
              {
                title: "来源字段",
                render: (_, r) => `${r.source_dataset_name}.${r.source_field_name}`,
              },
              {
                title: "类型",
                dataIndex: "lineage_type",
                width: 110,
                render: (v) => <Tag>{v}</Tag>,
              },
            ]}
          />
        </div>
      )}
    </>
  )
}
