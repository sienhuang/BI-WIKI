import { useEffect, useRef, useState } from "react"
import type { UIEvent } from "react"
import {
  Input, List, Tag, Empty, Button, Popconfirm, message, Segmented,
  Modal, Form, Select, Space, Spin,
} from "antd"
import {
  DeleteOutlined, EditOutlined, PlusOutlined, SaveOutlined, CloseOutlined,
  HistoryOutlined, RollbackOutlined, DiffOutlined,
} from "@ant-design/icons"
import ReactMarkdown from "react-markdown"
import { api } from "../api/client"
import type { Page, PageRevision } from "../api/types"
import { useStore } from "../store"
import { DiffView } from "../components/DiffView"

const TYPE_COLORS: Record<string, string> = {
  entity: "blue", concept: "purple", glossary: "gold", source: "green",
  query: "orange", synthesis: "magenta", comparison: "cyan",
  finding: "red", methodology: "geekblue", thesis: "volcano", metric: "lime",
}
// 与后端 page_types.GENERATION_WIKI_TYPES 对齐(补上原先漏掉的 finding/methodology/thesis)
const TYPE_OPTIONS = ["entity", "concept", "glossary", "source", "query", "comparison", "synthesis", "finding", "methodology", "thesis", "metric"]

export default function Wiki() {
  const { projectId } = useStore()
  const [pages, setPages] = useState<Page[]>([])
  const [active, setActive] = useState<Page | null>(null)
  const [kw, setKw] = useState("")
  const [kwDebounced, setKwDebounced] = useState("")  // 防抖后的关键词,驱动后端搜索
  const [typeFilter, setTypeFilter] = useState<string>("全部")

  // 输入停顿 300ms 才打后端,避免每个按键一个请求
  useEffect(() => {
    const t = setTimeout(() => setKwDebounced(kw.trim()), 300)
    return () => clearTimeout(t)
  }, [kw])

  // 编辑态
  const [editing, setEditing] = useState(false)
  const [editTitle, setEditTitle] = useState("")
  const [editBody, setEditBody] = useState("")
  const [saving, setSaving] = useState(false)

  // 修改历史
  const [revOpen, setRevOpen] = useState(false)
  const [revs, setRevs] = useState<PageRevision[]>([])
  // 选中要与「当前版本」对比的历史版本(null=不展示 diff)
  const [diffRev, setDiffRev] = useState<PageRevision | null>(null)

  const openHistory = async () => {
    if (!active) return
    setRevOpen(true)
    setRevs(await api.listRevisions(projectId!, active.slug))
  }
  // 保存成功后,问用户是否把这次修改建进向量索引(语义搜索/相关页需要)。
  // 取消 = 只保存不建索引;确定 = 调用 /index 单独向量化(不 bump 版本)。
  const askEmbed = (slug: string) => {
    Modal.confirm({
      title: "更新向量索引?",
      content: "确定后会把这次修改同步到向量索引,语义搜索 / 相关页才能检索到最新内容;取消则只保存、暂不建索引。",
      okText: "更新索引",
      cancelText: "暂不",
      onOk: async () => {
        try {
          await api.indexPage(projectId!, slug)
          message.success("已更新向量索引")
        } catch (e) {
          message.error(`建索引失败:${String(e)}`)
        }
      },
    })
  }

  const restore = async (version: number) => {
    if (!active) return
    const p = await api.restoreRevision(projectId!, active.slug, version)
    setActive(p)
    setRevOpen(false)
    message.success(`已恢复到 v${version}(新版本 v${p.version})`)
    loadMore(true)
    askEmbed(p.slug)
  }

  // 新建
  const [newOpen, setNewOpen] = useState(false)
  const [form] = Form.useForm()

  // 分页滚动加载
  const PAGE_SIZE = 30
  const [loading, setLoading] = useState(false)
  const [hasMore, setHasMore] = useState(true)
  const offsetRef = useRef(0)       // 已加载条数 = 下一批的 offset
  const loadingRef = useRef(false)  // 防止滚动事件并发触发重复请求

  // 拉取下一批。reset=true:清空从头加载(切项目 / 切类型 / 增删改后刷新)
  const loadMore = async (reset = false) => {
    if (!projectId) return
    if (loadingRef.current) return
    if (!reset && !hasMore) return
    loadingRef.current = true
    setLoading(true)
    const offset = reset ? 0 : offsetRef.current
    try {
      const type = typeFilter === "全部" ? undefined : typeFilter
      const batch = await api.listPages(projectId, {
        type,
        q: kwDebounced || undefined,  // 后端按 title/slug 搜索全量页(配合下方滚动分页)
        limit: PAGE_SIZE,
        offset,
      })
      setPages((prev) => (reset ? batch : [...prev, ...batch]))
      offsetRef.current = offset + batch.length
      setHasMore(batch.length === PAGE_SIZE)  // 返回不足一页 = 到底了
      if (reset && batch.length) setActive((a) => a ?? batch[0])
    } catch (e) {
      if (reset) setPages([])
      setHasMore(false)
      // 403 = 当前登录身份不拥有该项目(多租户隔离);其他 = 真错误
      message.error(String(e).includes("403") ? "无权访问该项目(归属其他用户)" : String(e))
    } finally {
      loadingRef.current = false
      setLoading(false)
    }
  }

  // 切项目 / 切类型筛选 / 关键词变化 → 重置分页并从后端重新加载第一批
  useEffect(() => {
    setActive(null)
    setEditing(false)
    setHasMore(true)
    offsetRef.current = 0
    loadMore(true)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [projectId, typeFilter, kwDebounced])

  // 列表滚到接近底部时加载下一批
  const onListScroll = (e: UIEvent<HTMLDivElement>) => {
    const el = e.currentTarget
    if (el.scrollHeight - el.scrollTop - el.clientHeight < 120) loadMore()
  }

  // 类型筛选用固定全集(分页下无法从已加载数据推断完整类型)
  const types = ["全部", ...TYPE_OPTIONS]

  const del = async (p: Page) => {
    await api.deletePage(projectId!, p.slug)
    message.success("已删除")
    if (active?.id === p.id) setActive(null)
    loadMore(true)
  }

  const startEdit = () => {
    if (!active) return
    setEditTitle(active.title)
    setEditBody(active.body)
    setEditing(true)
  }

  const saveEdit = async () => {
    if (!active) return
    setSaving(true)
    try {
      const updated = await api.upsertPage(projectId!, active.slug, {
        type: active.type,
        title: editTitle,
        body: editBody,
        frontmatter: active.frontmatter, // 保留 tags/sources 等
        expected_version: active.version, // 乐观锁:基于这个版本编辑
      })
      setActive(updated)
      setEditing(false)
      message.success(`已保存(v${updated.version})`)
      loadMore(true)
      askEmbed(updated.slug)
    } catch (e) {
      // 409 = 他人已修改;提示并刷新最新内容,避免覆盖
      if (String(e).includes("409")) {
        message.warning("他人已修改此页,已为你载入最新版本,请重新编辑后保存")
        const latest = await api.getPage(projectId!, active.slug)
        setActive(latest)
        setEditTitle(latest.title)
        setEditBody(latest.body)
      } else {
        message.error(String(e))
      }
    } finally {
      setSaving(false)
    }
  }

  const createPage = async () => {
    const v = await form.validateFields()
    try {
      const p = await api.upsertPage(projectId!, v.slug, { type: v.type, title: v.title, body: `# ${v.title}\n\n` })
      message.success("已创建")
      setNewOpen(false)
      form.resetFields()
      await loadMore(true)
      setActive(p)
      startEditWith(p)
    } catch (e) {
      message.error(String(e))
    }
  }
  const startEditWith = (p: Page) => {
    setEditTitle(p.title)
    setEditBody(p.body)
    setEditing(true)
  }

  return (
    <div style={{ display: "flex", gap: 16 }}>
      {/* 左:页面列表(搜索/筛选固定,列表区滚动加载) */}
      <div
        className="page-card wiki-list-col"
        style={{ display: "flex", flexDirection: "column", overflow: "hidden" }}
      >
        <Space.Compact style={{ width: "100%" }}>
          <Input.Search placeholder="搜索页面" value={kw} onChange={(e) => setKw(e.target.value)} />
          <Button icon={<PlusOutlined />} onClick={() => setNewOpen(true)}>新建</Button>
        </Space.Compact>
        <Segmented
          size="small"
          style={{ margin: "10px 0", maxWidth: "100%", overflow: "auto" }}
          options={types}
          value={typeFilter}
          onChange={(v) => setTypeFilter(v as string)}
        />
        <div style={{ flex: 1, overflowY: "auto", marginTop: 4 }} onScroll={onListScroll}>
        <List
          size="small"
          dataSource={pages}
          locale={{ emptyText: <Empty description={loading ? "加载中…" : "暂无页面"} /> }}
          renderItem={(p) => (
            <List.Item
              style={{
                cursor: "pointer",
                background: active?.id === p.id ? "#eef6ff" : undefined,
                borderRadius: 8, padding: "8px 10px",
              }}
              onClick={() => { setActive(p); setEditing(false) }}
              actions={[
                <Popconfirm title="删除此页?" onConfirm={() => del(p)} key="d">
                  <DeleteOutlined onClick={(e) => e.stopPropagation()} />
                </Popconfirm>,
              ]}
            >
              <div style={{ display: "flex", alignItems: "center", gap: 4, minWidth: 0, flex: 1 }}>
                <Tag color={TYPE_COLORS[p.type] ?? "default"} style={{ flexShrink: 0, marginInlineEnd: 0 }}>
                  {p.type}
                </Tag>
                <span
                  title={p.title}
                  style={{ overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}
                >
                  {p.title}
                </span>
              </div>
            </List.Item>
          )}
        />
          <div style={{ textAlign: "center", padding: "10px 0" }}>
            {loading ? (
              <Spin size="small" />
            ) : !hasMore && pages.length > 0 ? (
              <span className="muted">没有更多了</span>
            ) : null}
          </div>
        </div>
      </div>

      {/* 右:正文 / 编辑 */}
      <div className="page-card" style={{ flex: 1 }}>
        {!active ? (
          <Empty description="选择左侧一个页面查看,或点「新建」" style={{ marginTop: 120 }} />
        ) : editing ? (
          <>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 12 }}>
              <Input
                value={editTitle}
                onChange={(e) => setEditTitle(e.target.value)}
                style={{ fontSize: 18, fontWeight: 600, maxWidth: 480 }}
              />
              <Space>
                <Button icon={<CloseOutlined />} onClick={() => setEditing(false)}>取消</Button>
                <Button type="primary" icon={<SaveOutlined />} loading={saving} onClick={saveEdit}>保存</Button>
              </Space>
            </div>
            <div style={{ display: "flex", gap: 12, height: "calc(100vh - 220px)" }}>
              <Input.TextArea
                value={editBody}
                onChange={(e) => setEditBody(e.target.value)}
                style={{ flex: 1, fontFamily: "monospace", resize: "none" }}
                placeholder="Markdown 正文,支持 [[wikilink]] 互链"
              />
              <div className="markdown-body" style={{ flex: 1, overflow: "auto", borderLeft: "1px solid #eee", paddingLeft: 12 }}>
                <ReactMarkdown>{editBody}</ReactMarkdown>
              </div>
            </div>
          </>
        ) : (
          <>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <h2 style={{ margin: 0 }}>
                <Tag color={TYPE_COLORS[active.type] ?? "default"}>{active.type}</Tag>
                {active.title}
              </h2>
              <Space>
                <span className="muted">v{active.version} · {active.slug}</span>
                <Button icon={<HistoryOutlined />} onClick={openHistory}>历史</Button>
                <Button icon={<EditOutlined />} onClick={startEdit}>编辑</Button>
              </Space>
            </div>
            {Array.isArray(active.frontmatter?.sources) && (
              <div style={{ margin: "8px 0" }}>
                {active.frontmatter.sources.map((s: string) => (
                  <Tag key={s} bordered={false}>来源:{s}</Tag>
                ))}
              </div>
            )}
            <div className="markdown-body" style={{ marginTop: 12 }}>
              <ReactMarkdown>{active.body}</ReactMarkdown>
            </div>
          </>
        )}
      </div>

      <Modal title="修改历史" open={revOpen} onCancel={() => setRevOpen(false)} footer={null} width={620}>
        <List
          size="small"
          dataSource={revs}
          locale={{ emptyText: "暂无历史" }}
          renderItem={(r) => {
            const isCurrent = r.version === active?.version
            return (
              <List.Item
                actions={[
                  <Button
                    size="small"
                    icon={<DiffOutlined />}
                    disabled={isCurrent}
                    onClick={() => setDiffRev(r)}
                    key="c"
                  >
                    对比当前
                  </Button>,
                  <Button size="small" icon={<RollbackOutlined />} disabled={isCurrent} onClick={() => restore(r.version)} key="r">
                    恢复
                  </Button>,
                ]}
              >
                <List.Item.Meta
                  title={
                    <span>
                      {`v${r.version} · ${r.reason}${r.editor ? ` · ${r.editor}` : ""}`}
                      {isCurrent && <Tag color="green" style={{ marginLeft: 8 }}>当前</Tag>}
                    </span>
                  }
                  description={
                    <span className="muted">
                      {new Date(r.created_at).toLocaleString()} · {r.body.slice(0, 50)}…
                    </span>
                  }
                />
              </List.Item>
            )
          }}
        />
      </Modal>

      <Modal
        title={
          diffRev && active
            ? `版本对比:v${diffRev.version}(历史) → v${active.version}(当前)`
            : "版本对比"
        }
        open={!!diffRev}
        onCancel={() => setDiffRev(null)}
        width={900}
        footer={[
          <Button
            key="restore"
            icon={<RollbackOutlined />}
            onClick={() => diffRev && restore(diffRev.version)}
          >
            恢复到 v{diffRev?.version}
          </Button>,
          <Button key="close" type="primary" onClick={() => setDiffRev(null)}>
            关闭
          </Button>,
        ]}
      >
        {diffRev && active && (
          <>
            {diffRev.title !== active.title && (
              <div style={{ marginBottom: 8 }}>
                <span className="muted">标题:</span>{" "}
                <span style={{ textDecoration: "line-through", color: "#cf222e" }}>{diffRev.title}</span>{" "}
                → <span style={{ color: "#1a7f37" }}>{active.title}</span>
              </div>
            )}
            <DiffView oldText={diffRev.body} newText={active.body} />
          </>
        )}
      </Modal>

      <Modal title="新建页面" open={newOpen} onOk={createPage} onCancel={() => setNewOpen(false)} okText="创建">
        <Form form={form} layout="vertical" initialValues={{ type: "concept" }}>
          <Form.Item name="title" label="标题" rules={[{ required: true }]}>
            <Input placeholder="如:思维链" />
          </Form.Item>
          <Form.Item name="slug" label="slug(文件名,唯一)" rules={[{ required: true }]}>
            <Input placeholder="如:chain-of-thought 或 思维链" />
          </Form.Item>
          <Form.Item name="type" label="类型">
            <Select options={TYPE_OPTIONS.map((t) => ({ value: t, label: t }))} />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  )
}
