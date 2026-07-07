import { useEffect, useRef, useState } from "react"
import { Table, Tag, Button, Descriptions, Empty } from "antd"
import { ReloadOutlined, FileTextOutlined } from "@ant-design/icons"
import { api } from "../api/client"
import type { Job } from "../api/types"
import { useStore } from "../store"

const STATUS: Record<string, { color: string; text: string }> = {
  pending: { color: "default", text: "排队中" },
  running: { color: "processing", text: "运行中" },
  done: { color: "success", text: "完成" },
  error: { color: "error", text: "失败" },
}

// 页面类型 → 颜色(与知识库页面 TYPE_COLORS 保持一致)。标签文字直接显示类型标识本身。
const TYPE_COLORS: Record<string, string> = {
  entity: "blue", concept: "purple", source: "green",
  query: "orange", synthesis: "magenta", comparison: "cyan",
}

// 任务展开后的结果详情:源文件、生成的页面、审阅项、分析字数
function JobDetail({ job }: { job: Job }) {
  const res = job.result
  if (!res) {
    return (
      <Empty
        image={Empty.PRESENTED_IMAGE_SIMPLE}
        description={job.error ? "任务失败,无结果" : "任务尚未完成,暂无结果"}
        style={{ margin: "8px 0" }}
      />
    )
  }
  return (
    <Descriptions size="small" column={2} bordered style={{ background: "#fff" }}>
      <Descriptions.Item label="源文件" span={2}>
        <FileTextOutlined style={{ marginRight: 6 }} />
        {res.source_filename}
      </Descriptions.Item>
      <Descriptions.Item label="生成页数">{res.page_count}</Descriptions.Item>
      <Descriptions.Item label="审阅项">{res.review_count}</Descriptions.Item>
      <Descriptions.Item label="分析字数">{res.analysis_chars}</Descriptions.Item>
      <Descriptions.Item label="源 ID">
        <span className="muted">{res.source_id}</span>
      </Descriptions.Item>
      <Descriptions.Item label="生成的页面" span={2}>
        {res.written_pages?.length ? (
          res.written_pages.map((p) => (
            <Tag key={p.slug} color={TYPE_COLORS[p.type] ?? "default"} style={{ marginBottom: 4 }}>
              [{p.type}] {p.title}
              <span className="muted"> ({p.slug})</span>
            </Tag>
          ))
        ) : res.written_slugs?.length ? (
          // 旧任务结果无 written_pages,退回只显示 slug
          res.written_slugs.map((slug) => (
            <Tag key={slug} style={{ marginBottom: 4 }}>
              {slug}
            </Tag>
          ))
        ) : (
          <span className="muted">无</span>
        )}
      </Descriptions.Item>
    </Descriptions>
  )
}

const PAGE_SIZE = 15

export default function Jobs() {
  const { projectId } = useStore()
  const [jobs, setJobs] = useState<Job[]>([])
  const [page, setPage] = useState(1)
  const [hasMore, setHasMore] = useState(false)
  const timer = useRef<ReturnType<typeof setInterval>>()
  const pageRef = useRef(1)  // 让轮询定时器始终读到最新页码

  const load = () => {
    if (!projectId) return
    const p = pageRef.current
    api
      .listJobs(projectId, { limit: PAGE_SIZE, offset: (p - 1) * PAGE_SIZE })
      .then((batch) => {
        setJobs(batch)
        setHasMore(batch.length === PAGE_SIZE)  // 满页 = 可能还有下一页
      })
  }

  // 切项目回到第一页
  useEffect(() => {
    setPage(1)
  }, [projectId])

  // 项目 / 页码变化 → 拉对应页;同时启动 3 秒轮询(只刷新当前页)
  useEffect(() => {
    pageRef.current = page
    load()
    timer.current = setInterval(load, 3000)
    return () => clearInterval(timer.current)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [projectId, page])

  return (
    <div className="page-card">
      <div style={{ display: "flex", justifyContent: "space-between" }}>
        <h2 style={{ margin: 0 }}>任务</h2>
        <Button icon={<ReloadOutlined />} onClick={() => load()}>刷新</Button>
      </div>
      <Table
        rowKey="id"
        dataSource={jobs}
        style={{ marginTop: 16 }}
        pagination={{
          current: page,
          pageSize: PAGE_SIZE,
          // 后端不返回总数:用「已翻过的页 + 本页条数 + 是否还有下一页」撑出分页器
          total: (page - 1) * PAGE_SIZE + jobs.length + (hasMore ? 1 : 0),
          showSizeChanger: false,
          onChange: (p) => setPage(p),
        }}
        expandable={{
          expandedRowRender: (job) => <JobDetail job={job} />,
          // 完成或失败的任务才允许展开(有结果可看)
          rowExpandable: (job) => job.status === "done" || job.status === "error",
        }}
        columns={[
          { title: "类型", dataIndex: "type", width: 90 },
          {
            title: "状态",
            dataIndex: "status",
            width: 110,
            render: (s) => <Tag color={STATUS[s]?.color}>{STATUS[s]?.text ?? s}</Tag>,
          },
          { title: "进度 / 详情", dataIndex: "detail", render: (d, r) => r.error ? <span style={{ color: "#f5222d" }}>{r.error}</span> : d },
          {
            title: "结果",
            dataIndex: "result",
            width: 260,
            render: (res) =>
              res ? (
                <span className="muted">
                  {res.source_filename} → 生成 {res.page_count} 页 · 审阅 {res.review_count} 项
                </span>
              ) : (
                "—"
              ),
          },
          {
            title: "时间",
            dataIndex: "created_at",
            width: 160,
            render: (t) => new Date(t).toLocaleString(),
          },
        ]}
      />
    </div>
  )
}
