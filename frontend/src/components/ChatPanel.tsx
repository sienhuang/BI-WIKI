import { useEffect, useRef, useState } from "react"
import { Button, Input, Select, Tag, message, Spin, Empty, Modal, Popconfirm } from "antd"
import {
  PlusOutlined, SendOutlined, EditOutlined, DeleteOutlined, SaveOutlined, CheckOutlined,
} from "@ant-design/icons"
import ReactMarkdown from "react-markdown"
import { api } from "../api/client"
import type { Conversation, Message } from "../api/types"
import { useStore } from "../store"
import { slugify, timestampSuffix, titleFromContent, cleanChatContent } from "../utils/slug"

/**
 * 自包含的问答面板:会话切换 + 消息流 + 输入。
 * 不带任何外层布局(卡片/浮窗),由调用方决定外壳,因此能同时用于
 * 整页问答与右侧助手浮窗。height:100% 适配父容器。
 */
export default function ChatPanel() {
  const { projectId } = useStore()
  const [convs, setConvs] = useState<Conversation[]>([])
  const [cid, setCid] = useState<string | null>(null)
  const [messages, setMessages] = useState<Message[]>([])
  const [input, setInput] = useState("")
  const [streaming, setStreaming] = useState(false)
  const [streamText, setStreamText] = useState("")
  const [streamRefs, setStreamRefs] = useState<Message["references"]>([])
  const [renameOpen, setRenameOpen] = useState(false)
  const [renameValue, setRenameValue] = useState("")
  const bottomRef = useRef<HTMLDivElement>(null)

  const loadConvs = () => {
    if (!projectId) return
    api.listConversations(projectId).then((cs) => {
      setConvs(cs)
      setCid((cur) => cur ?? cs[0]?.id ?? null)  // 默认选最近一个会话
    })
  }
  useEffect(loadConvs, [projectId])

  useEffect(() => {
    if (cid && projectId) api.listMessages(projectId, cid).then(setMessages)
    else setMessages([])
  }, [cid, projectId])

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages, streamText])

  const newConv = async () => {
    const c = await api.createConversation(projectId!)
    setConvs((cs) => [c, ...cs])
    setCid(c.id)
  }

  const openRename = () => {
    const cur = convs.find((c) => c.id === cid)
    if (!cur) return
    setRenameValue(cur.title)
    setRenameOpen(true)
  }
  const doRename = async () => {
    const t = renameValue.trim()
    if (!t || !cid || !projectId) return
    const updated = await api.renameConversation(projectId, cid, t)
    setConvs((cs) => cs.map((c) => (c.id === cid ? updated : c)))
    setRenameOpen(false)
    message.success("已重命名")
  }
  const doDelete = async () => {
    if (!cid || !projectId) return
    await api.deleteConversation(projectId, cid)
    const rest = convs.filter((c) => c.id !== cid)
    setConvs(rest)
    setCid(rest[0]?.id ?? null)
    message.success("已删除会话")
  }

  const send = async () => {
    const q = input.trim()
    if (!q || !projectId || streaming) return
    // 没有会话时自动建一个,降低提问门槛
    let conv = cid
    if (!conv) {
      const c = await api.createConversation(projectId)
      setConvs((cs) => [c, ...cs])
      setCid(c.id)
      conv = c.id
    }
    setInput("")
    setMessages((m) => [
      ...m,
      { id: "tmp", conversation_id: conv!, role: "user", content: q, references: [], created_at: "" },
    ])
    setStreaming(true)
    setStreamText("")
    setStreamRefs([])
    try {
      await api.chatStream(projectId, conv!, q, (ev) => {
        if (ev.type === "references") setStreamRefs(ev.items)
        else if (ev.type === "token") setStreamText((t) => t + ev.text)
        else if (ev.type === "error") message.error(ev.message)
      })
      const msgs = await api.listMessages(projectId, conv!)
      setMessages(msgs)
    } catch (e) {
      message.error(String(e))
    } finally {
      setStreaming(false)
      setStreamText("")
      setStreamRefs([])
    }
  }

  // 把一条助手回答存成 wiki 的 query 页(参考 llm_wiki 的 Save to Wiki)。
  // BI-WIKI 是 DB 模式:直接 upsertPage(type=query),正文带上提问与引用来源(便于建图)。
  const saveToWiki = async (answer: string, question?: string, refs?: Message["references"]) => {
    if (!projectId) return
    const clean = cleanChatContent(answer)
    if (!clean) {
      message.warning("空内容,无法保存")
      return
    }
    const title = titleFromContent(question || clean)
    const slug = `chat-${slugify(title)}-${timestampSuffix()}`
    const parts: string[] = []
    if (question) parts.push(`> **问:** ${question.trim()}`, "")
    parts.push(clean)
    if (refs && refs.length) {
      parts.push("", "## 引用来源")
      for (const r of refs) parts.push(`- [[${r.slug}]] ${r.title}`)
    }
    const body = parts.join("\n")
    await api.upsertPage(projectId, slug, {
      type: "query",
      title,
      body,
      frontmatter: {
        tags: ["chat"],
        created: new Date().toISOString().slice(0, 10),
        sources: [],
        related: refs?.map((r) => r.slug) ?? [],
      },
    })
    message.success(`已保存到 Wiki:query/${slug}`)
  }

  if (!projectId) return <Empty description="请先选择项目" style={{ marginTop: 40 }} />

  return (
    <div style={{ display: "flex", flexDirection: "column", height: "100%", minHeight: 0 }}>
      {/* 会话切换条:选择 / 新建 / 重命名 / 删除 */}
      <div style={{ display: "flex", gap: 6, marginBottom: 8 }}>
        <Select
          size="small"
          style={{ flex: 1, minWidth: 0 }}
          placeholder="选择会话"
          value={cid ?? undefined}
          onChange={setCid}
          options={convs.map((c) => ({ value: c.id, label: c.title }))}
          notFoundContent="暂无会话"
        />
        <Button size="small" icon={<PlusOutlined />} onClick={newConv} title="新对话" />
        <Button size="small" icon={<EditOutlined />} disabled={!cid} onClick={openRename} title="重命名" />
        <Popconfirm
          title="删除此会话?"
          description="该会话的消息也会一并删除"
          okText="删除"
          okButtonProps={{ danger: true }}
          cancelText="取消"
          onConfirm={doDelete}
        >
          <Button size="small" danger icon={<DeleteOutlined />} disabled={!cid} title="删除会话" />
        </Popconfirm>
      </div>

      {/* 消息区 */}
      <div style={{ flex: 1, overflowY: "auto", minHeight: 0, paddingRight: 4 }}>
        {messages.length === 0 && !streaming && (
          <div className="muted" style={{ textAlign: "center", marginTop: 24 }}>
            基于知识库提问吧
          </div>
        )}
        {messages.map((m, i) => {
          // 助手消息可保存;附带其前一条用户提问作为上下文
          const prevQ =
            m.role !== "user"
              ? [...messages.slice(0, i)].reverse().find((x) => x.role === "user")?.content
              : undefined
          return (
            <Bubble
              key={i}
              role={m.role}
              content={m.content}
              refs={m.references}
              onSave={
                m.role !== "user" && m.content
                  ? () => saveToWiki(m.content, prevQ, m.references)
                  : undefined
              }
            />
          )
        })}
        {streaming && <Bubble role="assistant" content={streamText || "…"} refs={streamRefs} streaming />}
        <div ref={bottomRef} />
      </div>

      {/* 输入区 */}
      <div style={{ display: "flex", gap: 8, marginTop: 8 }}>
        <Input.TextArea
          value={input}
          onChange={(e) => setInput(e.target.value)}
          autoSize={{ minRows: 1, maxRows: 4 }}
          placeholder="基于知识库提问…(Enter 发送)"
          onPressEnter={(e) => {
            if (!e.shiftKey) {
              e.preventDefault()
              send()
            }
          }}
        />
        <Button type="primary" icon={<SendOutlined />} loading={streaming} onClick={send} />
      </div>

      <Modal
        title="重命名会话"
        open={renameOpen}
        onOk={doRename}
        onCancel={() => setRenameOpen(false)}
        okText="保存"
        cancelText="取消"
        destroyOnClose
      >
        <Input
          value={renameValue}
          onChange={(e) => setRenameValue(e.target.value)}
          onPressEnter={doRename}
          placeholder="会话标题"
          maxLength={100}
        />
      </Modal>
    </div>
  )
}

function Bubble({
  role,
  content,
  refs,
  streaming,
  onSave,
}: {
  role: string
  content: string
  refs: Message["references"]
  streaming?: boolean
  onSave?: () => Promise<void> | void
}) {
  const isUser = role === "user"
  const [saving, setSaving] = useState(false)
  const [saved, setSaved] = useState(false)

  const handleSave = async () => {
    if (!onSave || saving) return
    setSaving(true)
    try {
      await onSave()
      setSaved(true)
      setTimeout(() => setSaved(false), 2000)
    } catch (e) {
      message.error(String(e))
    } finally {
      setSaving(false)
    }
  }

  return (
    <div style={{ display: "flex", justifyContent: isUser ? "flex-end" : "flex-start", margin: "10px 0" }}>
      <div
        style={{
          maxWidth: "85%",
          background: isUser ? "#178FFF" : "#f5f6f8",
          color: isUser ? "#fff" : "#111",
          padding: "10px 14px",
          borderRadius: 12,
        }}
      >
        {isUser ? content : <div className="markdown-body"><ReactMarkdown>{content}</ReactMarkdown></div>}
        {streaming && <Spin size="small" style={{ marginLeft: 6 }} />}
        {!isUser && refs?.length > 0 && (
          <div style={{ marginTop: 8, borderTop: "1px solid #e3e4e5", paddingTop: 6 }}>
            <span className="muted" style={{ fontSize: 12 }}>来源:</span>
            {refs.map((r) => (
              <Tag key={r.slug} bordered={false} style={{ fontSize: 11 }}>
                {r.title}
              </Tag>
            ))}
          </div>
        )}
        {!isUser && !streaming && onSave && (
          <div style={{ marginTop: 6 }}>
            <Button
              size="small"
              type="text"
              icon={saved ? <CheckOutlined /> : <SaveOutlined />}
              loading={saving}
              onClick={handleSave}
              style={{ fontSize: 12, padding: "0 4px", height: 22, color: saved ? "#52c41a" : "#888" }}
            >
              {saved ? "已保存" : "保存到 Wiki"}
            </Button>
          </div>
        )}
      </div>
    </div>
  )
}
