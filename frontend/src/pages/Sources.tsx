import { useEffect, useRef, useState } from "react"
import { Button, Table, Upload, message, Modal, Tag, Space, Input } from "antd"
import { InboxOutlined, FileTextOutlined, ThunderboltOutlined, SearchOutlined } from "@ant-design/icons"
import { api } from "../api/client"
import type { Source } from "../api/types"
import { useStore } from "../store"

const PAGE_SIZE = 10

export default function Sources() {
  const { projectId } = useStore()
  const [sources, setSources] = useState<Source[]>([])
  const [page, setPage] = useState(1)
  const [hasMore, setHasMore] = useState(false)
  const [loading, setLoading] = useState(false)
  // source_id -> 最新一个 ingest 任务的状态(pending/running/done/error)
  const [jobBySource, setJobBySource] = useState<Record<string, string>>({})
  const [textModal, setTextModal] = useState<{ name: string; text: string } | null>(null)
  const [filename, setFilename] = useState("")  // 文件名过滤(已生效的值)
  const timer = useRef<ReturnType<typeof setInterval>>()
  const pageRef = useRef(1)  // 让轮询定时器始终读到最新页码
  const filenameRef = useRef("")  // 让轮询定时器始终读到最新过滤词

  const loadSources = (silent = false) => {
    if (!projectId) return
    const p = pageRef.current
    if (!silent) setLoading(true)
    api
      .listSources(projectId, {
        limit: PAGE_SIZE,
        offset: (p - 1) * PAGE_SIZE,
        filename: filenameRef.current || undefined,
      })
      .then((batch) => {
        setSources(batch)
        setHasMore(batch.length === PAGE_SIZE)
      })
      .finally(() => {
        if (!silent) setLoading(false)
      })
  }

  // 拉最近任务,按 source_id 建「最新状态」映射(任务列表已按时间倒序,首次出现即最新)
  const loadJobs = () => {
    if (!projectId) return
    api.listJobs(projectId, { limit: 100, offset: 0 }).then((jobs) => {
      const map: Record<string, string> = {}
      for (const j of jobs) {
        const sid = j.payload?.source_id
        if (sid && !(sid in map)) map[sid] = j.status
      }
      setJobBySource(map)
    })
  }

  const refresh = (silent = false) => {
    loadSources(silent)
    loadJobs()
  }

  // 切项目回到第一页
  useEffect(() => {
    setPage(1)
  }, [projectId])

  // 项目 / 页码变化 → 拉对应页;并每 3 秒轮询同步任务状态(静默刷新,不闪 loading)
  useEffect(() => {
    pageRef.current = page
    filenameRef.current = filename
    refresh()
    timer.current = setInterval(() => refresh(true), 3000)
    return () => clearInterval(timer.current)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [projectId, page, filename])

  // 提交文件名过滤:回到第 1 页(已在第 1 页则靠 filename 依赖触发重载)
  const applyFilter = (v: string) => {
    setFilename(v.trim())
    setPage(1)
  }

  // 综合「任务状态」与「ingested_at」推导来源导入状态
  const statusOf = (s: Source) => {
    const js = jobBySource[s.id]
    if (js === "pending" || js === "running") return <Tag color="processing">导入中</Tag>
    if (js === "error") return <Tag color="error">导入失败</Tag>
    if (s.ingested_at || js === "done") return <Tag color="green">已导入</Tag>
    return <Tag>未导入</Tag>
  }
  const isBusy = (s: Source) => {
    const js = jobBySource[s.id]
    return js === "pending" || js === "running"
  }

  const doIngest = async (s: Source) => {
    try {
      const job = await api.ingest(projectId!, s.id)
      message.success(`已提交 ingest 任务,可在「任务」页看进度(job ${job.id.slice(0, 8)}…)`)
      refresh()  // 立即刷新,状态变「导入中」
    } catch (e) {
      message.error(String(e))
    }
  }

  const viewText = async (s: Source) => {
    const r = await api.sourceText(projectId!, s.id)
    setTextModal({ name: r.filename, text: r.text })
  }

  return (
    <div className="page-card">
      <h2 style={{ marginTop: 0 }}>来源导入</h2>
      {/* 紧凑上传条:单行,去掉大图标和多余说明 */}
      <Upload.Dragger
        className="compact-upload"
        multiple
        showUploadList={false}
        customRequest={async ({ file, onSuccess, onError }) => {
          try {
            await api.uploadSource(projectId!, file as File)
            message.success(`已上传 ${(file as File).name}`)
            // 新文件按 created_at 排在第 1 页顶部:回到第 1 页才看得到
            if (page === 1) refresh()
            else setPage(1)
            onSuccess?.({})
          } catch (e) {
            message.error(String(e))
            onError?.(e as Error)
          }
        }}
        style={{ marginBottom: 12 }}
      >
        <p style={{ margin: "8px 0", fontSize: 13 }}>
          <InboxOutlined style={{ fontSize: 18, color: "#1677ff", marginRight: 8 }} />
          拖拽或点击上传文档(PDF / DOCX / PPTX / XLSX / TXT / MD / HTML),上传后点「生成」触发 ingest
        </p>
      </Upload.Dragger>

      <Table
        rowKey="id"
        size="small"
        loading={loading}
        dataSource={sources}
        pagination={{
          current: page,
          pageSize: PAGE_SIZE,
          // 后端不返回总数:用「已翻过的页 + 本页条数 + 是否还有下一页」撑出分页器
          total: (page - 1) * PAGE_SIZE + sources.length + (hasMore ? 1 : 0),
          showSizeChanger: false,
          onChange: (p) => setPage(p),
        }}
        columns={[
          {
            title: "文件名",
            dataIndex: "filename",
            // 列头内置搜索:服务端按文件名子串过滤(不区分大小写)
            filteredValue: filename ? [filename] : null,
            filterIcon: () => (
              <SearchOutlined style={{ color: filename ? "#1677ff" : undefined }} />
            ),
            filterDropdown: ({ confirm, clearFilters }) => (
              <div style={{ padding: 8 }} onKeyDown={(e) => e.stopPropagation()}>
                <Input.Search
                  allowClear
                  autoFocus
                  defaultValue={filename}
                  placeholder="按文件名筛选"
                  style={{ width: 220 }}
                  onSearch={(v) => {
                    applyFilter(v)
                    if (!v.trim()) clearFilters?.()
                    confirm()
                  }}
                />
              </div>
            ),
          },
          {
            title: "状态",
            width: 100,
            render: (_, s) => statusOf(s),
          },
          { title: "hash", dataIndex: "hash", width: 140, render: (h) => <span className="muted">{h.slice(0, 12)}…</span> },
          {
            title: "操作",
            width: 220,
            render: (_, s) => (
              <Space>
                <Button size="small" icon={<FileTextOutlined />} onClick={() => viewText(s)}>
                  文本
                </Button>
                <Button
                  size="small"
                  type="primary"
                  icon={<ThunderboltOutlined />}
                  loading={isBusy(s)}
                  disabled={isBusy(s)}
                  onClick={() => doIngest(s)}
                >
                  {isBusy(s) ? "导入中" : "生成"}
                </Button>
              </Space>
            ),
          },
        ]}
      />

      <Modal
        title={`抽取文本:${textModal?.name}`}
        open={!!textModal}
        onCancel={() => setTextModal(null)}
        footer={null}
        width={800}
      >
        <pre style={{ whiteSpace: "pre-wrap", maxHeight: 480, overflow: "auto" }}>
          {textModal?.text?.slice(0, 20000) || "(空)"}
        </pre>
      </Modal>
    </div>
  )
}
