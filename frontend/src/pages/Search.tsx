import { useState } from "react"
import { Input, List, Tag, Modal, message } from "antd"
import ReactMarkdown from "react-markdown"
import { api } from "../api/client"
import type { Page, SearchHit } from "../api/types"
import { useStore } from "../store"

const TYPE_COLORS: Record<string, string> = {
  entity: "blue", concept: "purple", glossary: "gold", source: "green", query: "orange",
}

export default function Search() {
  const { projectId } = useStore()
  const [hits, setHits] = useState<SearchHit[]>([])
  const [loading, setLoading] = useState(false)
  const [searched, setSearched] = useState(false)
  const [page, setPage] = useState<Page | null>(null)

  const run = async (q: string) => {
    if (!q.trim() || !projectId) return
    setLoading(true)
    setSearched(true)
    try {
      setHits(await api.search(projectId, q, 15))
    } catch (e) {
      message.error(String(e))
    } finally {
      setLoading(false)
    }
  }

  const openPage = async (slug: string) => {
    try {
      setPage(await api.getPage(projectId!, slug))
    } catch (e) {
      message.error(String(e))
    }
  }

  return (
    <div className="page-card">
      <h2>检索(关键词 + 向量混合)</h2>
      <Input.Search
        size="large"
        placeholder="输入问题或关键词,如「远程 shuffle 服务」"
        enterButton="搜索"
        loading={loading}
        onSearch={run}
        style={{ maxWidth: 640 }}
      />
      <List
        style={{ marginTop: 20 }}
        loading={loading}
        dataSource={hits}
        locale={{ emptyText: searched ? "没有匹配结果" : "输入关键词开始检索" }}
        renderItem={(h, i) => (
          <List.Item
            style={{ cursor: "pointer" }}
            onClick={() => openPage(h.slug)}
            actions={[<span className="muted" key="s">score {h.score.toFixed(4)}</span>]}
          >
            <List.Item.Meta
              avatar={<Tag color={TYPE_COLORS[h.type] ?? "default"}>{h.type}</Tag>}
              title={`${i + 1}. ${h.title}`}
              description={<span className="muted">{h.slug}</span>}
            />
          </List.Item>
        )}
      />

      <Modal title={page?.title} open={!!page} onCancel={() => setPage(null)} footer={null} width={760}>
        <div className="markdown-body">
          <ReactMarkdown>{page?.body ?? ""}</ReactMarkdown>
        </div>
      </Modal>
    </div>
  )
}
