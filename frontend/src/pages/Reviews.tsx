import { useEffect, useState } from "react"
import { List, Tag, Button, Segmented, Space, message, Empty, Modal, Table, Alert } from "antd"
import { ThunderboltOutlined } from "@ant-design/icons"
import { api } from "../api/client"
import type { ReviewItem, GlossaryEnrichProposal } from "../api/types"
import { useStore } from "../store"

const TYPE_LABEL: Record<string, { color: string; text: string }> = {
  contradiction: { color: "red", text: "矛盾" },
  duplicate: { color: "orange", text: "重复" },
  "missing-page": { color: "blue", text: "缺页" },
  suggestion: { color: "green", text: "建议" },
  "glossary-term": { color: "gold", text: "词条" },
}

export default function Reviews() {
  const { projectId } = useStore()
  const [items, setItems] = useState<ReviewItem[]>([])
  const [filter, setFilter] = useState<string>("open")

  // glossary 补库映射:预览 Modal 状态
  const [enrichOpen, setEnrichOpen] = useState(false)
  const [enrichLoading, setEnrichLoading] = useState(false)
  const [enrichWriting, setEnrichWriting] = useState(false)
  const [proposals, setProposals] = useState<GlossaryEnrichProposal[]>([])
  const [selectedSlugs, setSelectedSlugs] = useState<string[]>([])   // 勾选要写入的词条

  const load = () => {
    if (!projectId) return
    const status = filter === "all" ? undefined : filter
    api.listReviews(projectId, status).then(setItems)
  }
  useEffect(load, [projectId, filter])

  const resolve = async (r: ReviewItem, action: string) => {
    try {
      const res = await api.resolveReview(projectId!, r.id, action)
      message.success(res.created_slug ? `已建页:${res.created_slug}` : `已处理:${action}`)
      load()
    } catch (e) {
      message.error(String(e))
    }
  }

  // 预览:apply=false 拉候选映射
  const previewEnrich = async () => {
    if (!projectId) return
    setEnrichLoading(true)
    setEnrichOpen(true)
    try {
      const res = await api.enrichGlossary(projectId, false)
      setProposals(res.proposals)
      // 默认勾选所有「有映射可写」的词条
      setSelectedSlugs(res.proposals.filter((p) => p.expansions.length > 0).map((p) => p.slug))
    } catch (e) {
      message.error(String(e))
      setEnrichOpen(false)
    } finally {
      setEnrichLoading(false)
    }
  }

  // 确认写入:apply=true,只写勾选的
  const applyEnrich = async () => {
    if (!projectId) return
    setEnrichWriting(true)
    try {
      const res = await api.enrichGlossary(projectId, true, selectedSlugs)
      const n = res.proposals.filter((p) => p.applied).length
      message.success(n > 0 ? `已写入 ${n} 个词条的库映射` : "没有可写入的映射")
      setEnrichOpen(false)
      load()
    } catch (e) {
      message.error(String(e))
    } finally {
      setEnrichWriting(false)
    }
  }

  const writable = selectedSlugs.length

  return (
    <div className="page-card">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <h2 style={{ margin: 0 }}>审阅</h2>
        <Space>
          <Button icon={<ThunderboltOutlined />} onClick={previewEnrich}>
            补全词条库映射
          </Button>
          <Segmented
            options={[
              { label: "待处理", value: "open" },
              { label: "已处理", value: "resolved" },
              { label: "全部", value: "all" },
            ]}
            value={filter}
            onChange={(v) => setFilter(v as string)}
          />
        </Space>
      </div>

      <List
        style={{ marginTop: 16 }}
        dataSource={items}
        locale={{ emptyText: <Empty description="没有审阅项" /> }}
        renderItem={(r) => {
          const t = TYPE_LABEL[r.type] ?? { color: "default", text: r.type }
          return (
            <List.Item
              actions={
                r.status === "open"
                  ? [
                      <Space key="a">
                        {(r.options.length ? r.options : ["Skip"]).map((opt) => (
                          <Button
                            key={opt}
                            size="small"
                            type={opt === "Skip" || opt === "忽略" ? "default" : "primary"}
                            onClick={() => resolve(r, opt)}
                          >
                            {opt === "Create Page" ? "建页" : opt === "Skip" ? "忽略" : opt}
                          </Button>
                        ))}
                      </Space>,
                    ]
                  : [<Tag color="default" key="done">已 {r.resolved_action}</Tag>]
              }
            >
              <List.Item.Meta
                avatar={<Tag color={t.color}>{t.text}</Tag>}
                title={r.title}
                description={
                  <div>
                    <div>{r.description}</div>
                    {r.search_queries.length > 0 && (
                      <div style={{ marginTop: 6 }}>
                        <span className="muted" style={{ fontSize: 12 }}>可深挖:</span>
                        {r.search_queries.map((q) => (
                          <Tag key={q} bordered={false} style={{ fontSize: 11 }}>{q}</Tag>
                        ))}
                      </div>
                    )}
                  </div>
                }
              />
            </List.Item>
          )
        }}
      />

      <Modal
        title="补全词条库映射(预览)"
        open={enrichOpen}
        onCancel={() => setEnrichOpen(false)}
        width={760}
        footer={[
          <Button key="cancel" onClick={() => setEnrichOpen(false)}>取消</Button>,
          <Button
            key="apply"
            type="primary"
            loading={enrichWriting}
            disabled={writable === 0}
            onClick={applyEnrich}
          >
            确认写入{writable > 0 ? `(${writable})` : ""}
          </Button>,
        ]}
      >
        <Alert
          type="info"
          showIcon
          style={{ marginBottom: 12 }}
          message="从已入库的 metric/entity 页匹配库前缀,回填到词条页的「对应库/前缀」。只做字面匹配、不臆造;前缀匹配为低置信,请核对后再勾选写入。仅勾选的词条会被写入。"
        />
        <Table<GlossaryEnrichProposal>
          size="small"
          rowKey="slug"
          loading={enrichLoading}
          dataSource={proposals}
          pagination={false}
          rowSelection={{
            selectedRowKeys: selectedSlugs,
            onChange: (keys) => setSelectedSlugs(keys as string[]),
            // 无可写映射的词条(expansions 空)不可勾选
            getCheckboxProps: (r) => ({ disabled: r.expansions.length === 0 }),
          }}
          columns={[
            { title: "词条", dataIndex: "title", width: 120 },
            {
              title: "别名",
              dataIndex: "aliases",
              render: (a: string[]) => a.map((x) => <Tag key={x} bordered={false}>{x}</Tag>),
            },
            {
              title: "精确匹配",
              dataIndex: "exact",
              width: 130,
              render: (c: string[]) =>
                c.length ? c.map((x) => <Tag color="green" key={x}>{x}</Tag>) : <span className="muted">—</span>,
            },
            {
              title: "前缀(需确认)",
              dataIndex: "prefix",
              width: 130,
              render: (c: string[]) =>
                c.length ? c.map((x) => <Tag color="gold" key={x}>{x}</Tag>) : <span className="muted">—</span>,
            },
            {
              title: "拟写入",
              dataIndex: "expansions",
              render: (e: string[]) =>
                e.length ? <code>{e.join("、")}</code> : <span className="muted">无匹配,跳过</span>,
            },
          ]}
        />
      </Modal>
    </div>
  )
}
