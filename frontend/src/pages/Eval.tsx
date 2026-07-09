import { useEffect, useMemo, useRef, useState } from "react"
import {
  Button, Table, Tag, Space, Modal, Input, Switch, message, Tabs, Popconfirm,
  Empty, Tooltip, Select, List, Badge, Progress, Alert,
} from "antd"
import {
  PlusOutlined, PlayCircleOutlined, ImportOutlined, ReloadOutlined,
  DeleteOutlined, EditOutlined, FolderOutlined, FolderAddOutlined,
} from "@ant-design/icons"
import * as echarts from "echarts"
import { api } from "../api/client"
import type { EvalFolder, EvalItem, EvalRun, EvalResult } from "../api/types"
import { useStore } from "../store"

const STATUS_COLOR: Record<string, string> = {
  pending: "default", running: "processing", done: "success", error: "error",
}
function scoreColor(s: number | null): string {
  if (s == null) return "default"
  if (s >= 85) return "green"
  if (s >= 70) return "lime"
  if (s >= 50) return "orange"
  return "red"
}

export default function Eval() {
  const { projectId } = useStore()
  const [tab, setTab] = useState("set")
  return (
    <div className="page-card" style={{ flex: 1 }}>
      {!projectId ? (
        <Empty description="请先选择项目" style={{ marginTop: 120 }} />
      ) : (
        <Tabs
          activeKey={tab}
          onChange={setTab}
          items={[
            { key: "set", label: "评测集", children: <EvalSet projectId={projectId} /> },
            { key: "runs", label: "运行记录", children: <EvalRuns projectId={projectId} active={tab === "runs"} /> },
          ]}
        />
      )}
    </div>
  )
}

// ───────────────── 评测集(文件夹 + 题目)─────────────────
function EvalSet({ projectId }: { projectId: string }) {
  const [folders, setFolders] = useState<EvalFolder[]>([])
  const [sel, setSel] = useState<string>("全部") // 文件夹 id 或 "全部"
  const [items, setItems] = useState<EvalItem[]>([])
  const [loading, setLoading] = useState(false)

  // 题目编辑
  const [editOpen, setEditOpen] = useState(false)
  const [editing, setEditing] = useState<EvalItem | null>(null)
  const [q, setQ] = useState("")
  const [ref, setRef] = useState("")
  const [exp, setExp] = useState<string[]>([])   // 金标页 slug/通配符(召回率 hit@k)
  const [goal, setGoal] = useState("")           // 召回要求(自然语言,LLM 判定)
  const [fid, setFid] = useState<string | undefined>(undefined)
  // 金标页选择器:按标题/slug 远程搜项目页面,避免凭空填 slug
  const [pageOpts, setPageOpts] = useState<{ value: string; label: string }[]>([])
  const pageTimer = useRef<ReturnType<typeof setTimeout>>()
  const searchPages = (kw: string) => {
    clearTimeout(pageTimer.current)
    pageTimer.current = setTimeout(async () => {
      const ps = await api.listPages(projectId, { q: kw || undefined, limit: 20 })
      setPageOpts(ps.map((p) => ({ value: p.slug, label: `${p.title} · ${p.slug} [${p.type}]` })))
    }, 250)
  }

  const loadFolders = async () => setFolders(await api.listEvalFolders(projectId))
  const loadItems = async () => {
    setLoading(true)
    try {
      setItems(await api.listEvalItems(projectId, sel === "全部" ? null : sel))
    } finally {
      setLoading(false)
    }
  }
  useEffect(() => { loadFolders() /* eslint-disable-next-line */ }, [projectId])
  useEffect(() => { loadItems() /* eslint-disable-next-line */ }, [projectId, sel])

  const total = useMemo(() => folders.reduce((a, f) => a + f.item_count, 0), [folders])
  const defaultFid = folders.find((f) => f.name === "默认")?.id

  const newFolder = async () => {
    let name = ""
    Modal.confirm({
      title: "新建文件夹",
      content: <Input placeholder="如:血缘测试集" onChange={(e) => (name = e.target.value)} />,
      onOk: async () => {
        if (!name.trim()) return
        const f = await api.createEvalFolder(projectId, name.trim())
        await loadFolders()
        setSel(f.id)
      },
    })
  }
  const renameFolder = (f: EvalFolder) => {
    let name = f.name
    Modal.confirm({
      title: "重命名文件夹",
      content: <Input defaultValue={f.name} onChange={(e) => (name = e.target.value)} />,
      onOk: async () => { await api.renameEvalFolder(projectId, f.id, name.trim() || f.name); loadFolders() },
    })
  }
  const delFolder = async (f: EvalFolder) => {
    await api.deleteEvalFolder(projectId, f.id)
    message.success(`已删除「${f.name}」,题目已移到「默认」`)
    if (sel === f.id) setSel("全部")
    loadFolders(); loadItems()
  }

  const openNew = () => {
    setEditing(null); setQ(""); setRef(""); setExp([]); setGoal("")
    setFid(sel !== "全部" ? sel : defaultFid)
    searchPages("")
    setEditOpen(true)
  }
  const openEdit = (it: EvalItem) => {
    setEditing(it); setQ(it.question); setRef(it.reference_answer ?? ""); setExp(it.expected_slugs ?? [])
    setGoal(it.recall_goal ?? "")
    setFid(it.folder_id ?? defaultFid)
    searchPages("")
    setEditOpen(true)
  }
  const save = async () => {
    if (!q.trim()) { message.warning("问题不能为空"); return }
    const base: { question: string; reference_answer: string | null; expected_slugs: string[]; recall_goal: string | null; folder_id?: string } = {
      question: q.trim(), reference_answer: ref.trim() || null, expected_slugs: exp, recall_goal: goal.trim() || "",
    }
    if (fid) base.folder_id = fid
    if (editing) await api.updateEvalItem(projectId, editing.id, base)
    else await api.createEvalItem(projectId, base)
    setEditOpen(false)
    message.success("已保存")
    loadFolders(); loadItems()
  }
  const del = async (it: EvalItem) => { await api.deleteEvalItem(projectId, it.id); loadFolders(); loadItems() }
  const toggle = async (it: EvalItem, enabled: boolean) => { await api.updateEvalItem(projectId, it.id, { enabled }); loadItems() }
  const importChat = async () => {
    const added = await api.importEvalFromChat(projectId, 20, sel === "全部" ? defaultFid : sel)
    message.success(`从历史对话导入 ${added.length} 道题`)
    loadFolders(); loadItems()
  }

  return (
    <div style={{ display: "flex", gap: 16 }}>
      {/* 左:文件夹 */}
      <div style={{ width: 220, flexShrink: 0 }}>
        <Button block icon={<FolderAddOutlined />} onClick={newFolder} style={{ marginBottom: 8 }}>新建文件夹</Button>
        <List
          size="small"
          bordered
          dataSource={[{ id: "全部", name: "全部", item_count: total } as EvalFolder, ...folders]}
          renderItem={(f) => (
            <List.Item
              style={{ cursor: "pointer", background: sel === f.id ? "#eef6ff" : undefined, padding: "6px 10px" }}
              onClick={() => setSel(f.id)}
              actions={
                f.id !== "全部" && f.name !== "默认"
                  ? [
                      <EditOutlined key="e" onClick={(e) => { e.stopPropagation(); renameFolder(f) }} />,
                      <Popconfirm key="d" title="删除文件夹?题目会移到「默认」" onConfirm={() => delFolder(f)}>
                        <DeleteOutlined onClick={(e) => e.stopPropagation()} style={{ color: "#cf222e" }} />
                      </Popconfirm>,
                    ]
                  : []
              }
            >
              <Space size={6}>
                <FolderOutlined />
                <span>{f.name}</span>
                <Badge count={f.item_count} showZero style={{ backgroundColor: "#bbb" }} />
              </Space>
            </List.Item>
          )}
        />
      </div>

      {/* 右:题目 */}
      <div style={{ flex: 1, minWidth: 0 }}>
        <Space style={{ marginBottom: 12 }} wrap>
          <Button type="primary" icon={<PlusOutlined />} onClick={openNew}>加题</Button>
          <Tooltip title="把历史对话里的用户问题去重后导入当前文件夹(最近 20 条)">
            <Button icon={<ImportOutlined />} onClick={importChat}>从对话导入</Button>
          </Tooltip>
          <Button icon={<ReloadOutlined />} onClick={() => { loadFolders(); loadItems() }}>刷新</Button>
          <span className="muted">{sel === "全部" ? "全部" : folders.find((f) => f.id === sel)?.name} · 启用 {items.filter((i) => i.enabled).length}/{items.length} 题</span>
        </Space>
        <Table<EvalItem>
          rowKey="id"
          size="small"
          loading={loading}
          dataSource={items}
          pagination={{ pageSize: 20, hideOnSinglePage: true }}
          columns={[
            ...(sel === "全部"
              ? [{ title: "文件夹", dataIndex: "folder_name", width: 120, render: (v: string) => <Tag color="geekblue">{v}</Tag> }]
              : []),
            { title: "问题", dataIndex: "question", ellipsis: true },
            {
              title: "参考答案", dataIndex: "reference_answer", width: 190, ellipsis: true,
              render: (v: string | null) => v ? <span>{v}</span> : <span className="muted">(无,看检索支撑)</span>,
            },
            {
              title: "召回标准", width: 180,
              render: (_: unknown, it: EvalItem) => {
                const slugs = it.expected_slugs || []
                if (!slugs.length && !it.recall_goal) return <span className="muted">(不计召回)</span>
                return (
                  <Space size={2} wrap>
                    {slugs.map((s) => <Tag key={s} color="blue" style={{ marginInlineEnd: 2 }}>{s}</Tag>)}
                    {it.recall_goal && <Tooltip title={it.recall_goal}><Tag color="purple">NL</Tag></Tooltip>}
                  </Space>
                )
              },
            },
            { title: "启用", dataIndex: "enabled", width: 60, render: (v: boolean, it: EvalItem) => <Switch size="small" checked={v} onChange={(c) => toggle(it, c)} /> },
            {
              title: "操作", width: 80,
              render: (_: unknown, it: EvalItem) => (
                <Space>
                  <EditOutlined onClick={() => openEdit(it)} />
                  <Popconfirm title="删除此题?" onConfirm={() => del(it)}>
                    <DeleteOutlined style={{ color: "#cf222e" }} />
                  </Popconfirm>
                </Space>
              ),
            },
          ]}
        />
      </div>

      <Modal
        title={editing ? "编辑题目" : "新增题目"}
        open={editOpen} onOk={save} onCancel={() => setEditOpen(false)}
        okText="保存" cancelText="取消" destroyOnClose
      >
        <div style={{ marginBottom: 8 }}>文件夹</div>
        <Select
          style={{ width: "100%" }} value={fid} onChange={setFid}
          options={folders.map((f) => ({ value: f.id, label: f.name }))}
          placeholder="选择文件夹"
        />
        <div style={{ margin: "12px 0 8px" }}>问题</div>
        <Input.TextArea value={q} onChange={(e) => setQ(e.target.value)} autoSize={{ minRows: 2, maxRows: 5 }} placeholder="如:拍卖行上架物品表有哪些关键字段?" />
        <div style={{ margin: "12px 0 8px" }}>参考答案 / 要点(可选)</div>
        <Input.TextArea value={ref} onChange={(e) => setRef(e.target.value)} autoSize={{ minRows: 2, maxRows: 6 }} placeholder="留空则裁判只看回答是否被检索内容支撑、有无臆造" />
        <div style={{ margin: "12px 0 8px" }}>期望命中页 / 通配符(可选,用于召回率 hit@k)</div>
        <Select
          mode="tags" style={{ width: "100%" }} value={exp} onChange={setExp}
          showSearch filterOption={false} onSearch={searchPages} options={pageOpts}
          tokenSeparators={[",", "，", " "]} notFoundContent={null}
          placeholder="搜页面选,或直接输通配符(如 db_xx.*、*dau*);任一检索页命中任一项即算召回"
        />
        <div style={{ margin: "12px 0 8px" }}>召回要求(可选,自然语言,由 LLM 判定是否满足)</div>
        <Input.TextArea
          value={goal} onChange={(e) => setGoal(e.target.value)}
          autoSize={{ minRows: 1, maxRows: 4 }}
          placeholder="如:应检索到与英雄基础属性相关的表。通配符没命中时才走它;两者留空=该题不计召回"
        />
      </Modal>
    </div>
  )
}

// ───────────────── 运行记录 ─────────────────
function EvalRuns({ projectId, active }: { projectId: string; active: boolean }) {
  const [runs, setRuns] = useState<EvalRun[]>([])
  const [folders, setFolders] = useState<EvalFolder[]>([])
  const [scope, setScope] = useState<string>("全部") // 文件夹 id 或 "全部"
  const [loading, setLoading] = useState(false)
  const [running, setRunning] = useState(false)
  const [runOpen, setRunOpen] = useState(false)   // 运行前填备注的弹窗
  const [note, setNote] = useState("")
  const [detail, setDetail] = useState<{ run: EvalRun; results: EvalResult[] } | null>(null)
  const chartRef = useRef<HTMLDivElement>(null)
  const chartInst = useRef<echarts.ECharts>()

  const load = async () => {
    setLoading(true)
    try {
      const [r, f] = await Promise.all([api.listEvalRuns(projectId), api.listEvalFolders(projectId)])
      setRuns(r); setFolders(f)
    } finally {
      setLoading(false)
    }
  }
  useEffect(() => { if (active) load() /* eslint-disable-next-line */ }, [projectId, active])

  // 评估范围同时过滤运行记录:选某文件夹 → 只看该文件夹的历史运行
  const shownRuns = useMemo(
    () => (scope === "全部" ? runs : runs.filter((r) => r.folder_id === scope)),
    [runs, scope]
  )

  useEffect(() => {
    if (!active) return
    const pending = runs.some((r) => r.status === "pending" || r.status === "running")
    if (!pending) return
    const t = setInterval(load, 3000)
    return () => clearInterval(t)
    // eslint-disable-next-line
  }, [runs, active])

  // 趋势图:总均分 + 每个文件夹一条线(随评估范围过滤)
  useEffect(() => {
    if (!active || !chartRef.current) return
    const inst = chartInst.current ?? echarts.init(chartRef.current)
    chartInst.current = inst
    const done = [...shownRuns].filter((r) => r.avg_score != null).reverse()
    const x = done.map((r) => new Date(r.created_at).toLocaleString().slice(5, -3))
    const allFolders = Array.from(new Set(done.flatMap((r) => Object.keys(r.folder_scores || {})))).sort()
    const series: any[] = [{
      name: "总均分", type: "line", smooth: true, data: done.map((r) => r.avg_score),
      lineStyle: { width: 3 }, z: 3,
    }]
    for (const name of allFolders) {
      series.push({
        name, type: "line", smooth: true, connectNulls: true,
        data: done.map((r) => r.folder_scores?.[name]?.avg ?? null),
      })
    }
    inst.setOption({
      legend: { type: "scroll", top: 0 },
      grid: { left: 40, right: 16, top: 30, bottom: 28 },
      tooltip: { trigger: "axis" },
      xAxis: { type: "category", data: x },
      yAxis: { type: "value", min: 0, max: 100 },
      series,
    }, true)
    inst.resize()
  }, [shownRuns, active])

  const run = async () => {
    setRunning(true)
    try {
      await api.triggerEvalRun(projectId, note.trim(), scope === "全部" ? null : scope)
      message.success("已发起评测,稍候自动刷新分数")
      setRunOpen(false)
      setNote("")
      await load()
    } catch (e) {
      message.error(String(e))
    } finally {
      setRunning(false)
    }
  }
  const openDetail = async (r: EvalRun) => setDetail(await api.getEvalRun(projectId, r.id))

  const doneRuns = shownRuns.filter((r) => r.status === "done")
  const latest = doneRuns[0]
  const prev = doneRuns[1]
  const delta = latest?.avg_score != null && prev?.avg_score != null ? latest.avg_score - prev.avg_score : null

  return (
    <>
      <Space style={{ marginBottom: 12 }} wrap>
        <span className="muted">评估范围:</span>
        <Select
          size="small" style={{ minWidth: 150 }} value={scope} onChange={setScope}
          options={[{ value: "全部", label: "全部文件夹" }, ...folders.map((f) => ({ value: f.id, label: `${f.name} (${f.item_count})` }))]}
        />
        <Button type="primary" icon={<PlayCircleOutlined />} loading={running} onClick={() => setRunOpen(true)}>运行评估</Button>
        <Button icon={<ReloadOutlined />} onClick={load}>刷新</Button>
        {latest?.avg_score != null && (
          <span>
            最新均分 <Tag color={scoreColor(latest.avg_score)}>{latest.avg_score}</Tag>
            {delta != null && (
              <Tag color={delta > 0 ? "green" : delta < 0 ? "red" : "default"}>
                {delta > 0 ? "↑" : delta < 0 ? "↓" : "→"} {Math.abs(delta).toFixed(1)}(较上次)
              </Tag>
            )}
          </span>
        )}
        {latest?.recall_rate != null && (
          <span>召回率 <Tag color="blue">{(latest.recall_rate * 100).toFixed(0)}%</Tag></span>
        )}
      </Space>

      {(() => {
        const cur = shownRuns.find((r) => r.status === "running" || r.status === "pending")
        if (!cur) return null
        const pct = cur.item_count ? Math.round((cur.done_count / cur.item_count) * 100) : 0
        return (
          <Alert
            type="info" showIcon style={{ marginBottom: 12 }}
            message={
              <Space size="middle" style={{ width: "100%" }}>
                <span>{cur.status === "running" ? "评估进行中" : "排队中"}</span>
                <Progress
                  percent={pct} size="small" status="active"
                  style={{ width: 320 }} format={() => `${cur.done_count}/${cur.item_count}`}
                />
                <span className="muted" style={{ fontSize: 12 }}>每 3 秒自动刷新</span>
              </Space>
            }
          />
        )
      })()}

      {latest && Object.keys(latest.folder_scores || {}).length > 0 && (
        <div style={{ marginBottom: 10 }}>
          <span className="muted" style={{ fontSize: 12, marginRight: 6 }}>最新各文件夹:</span>
          {Object.entries(latest.folder_scores).map(([name, s]) => (
            <Tag key={name} color={scoreColor(s.avg)}>{name} {s.avg}<span style={{ opacity: 0.6 }}>·{s.count}</span></Tag>
          ))}
        </div>
      )}

      <div ref={chartRef} style={{ height: 220, marginBottom: 12 }} />

      <Table<EvalRun>
        rowKey="id"
        size="small"
        loading={loading}
        dataSource={shownRuns}
        pagination={{ pageSize: 10, hideOnSinglePage: true }}
        onRow={(r) => ({ onClick: () => r.status === "done" && openDetail(r), style: { cursor: r.status === "done" ? "pointer" : "default" } })}
        columns={[
          { title: "时间", dataIndex: "created_at", width: 160, render: (v: string) => new Date(v).toLocaleString() },
          { title: "触发", dataIndex: "trigger", width: 66, render: (v: string) => v === "scheduled" ? "定时" : "手动" },
          {
            title: "状态", dataIndex: "status", width: 150,
            render: (v: string, r: EvalRun) => {
              if (v === "running" || v === "pending") {
                const pct = r.item_count ? Math.round((r.done_count / r.item_count) * 100) : 0
                return (
                  <Space direction="vertical" size={2} style={{ width: "100%" }}>
                    <Tag color={STATUS_COLOR[v]}>{v === "running" ? "评估中" : "排队中"}</Tag>
                    <Progress
                      percent={pct} size="small" status="active"
                      format={() => `${r.done_count}/${r.item_count}`}
                    />
                  </Space>
                )
              }
              return <Tag color={STATUS_COLOR[v]}>{v}</Tag>
            },
          },
          { title: "题数", dataIndex: "item_count", width: 60 },
          {
            title: "均分", dataIndex: "avg_score", width: 80,
            render: (v: number | null) => v == null ? <span className="muted">—</span> : <Tag color={scoreColor(v)}>{v}</Tag>,
          },
          {
            title: "召回率", dataIndex: "recall_rate", width: 80,
            render: (v: number | null) => v == null ? <span className="muted">—</span> : <Tag color="blue">{(v * 100).toFixed(0)}%</Tag>,
          },
          {
            title: "备注", dataIndex: "note", width: 200, ellipsis: true,
            render: (v: string) => v ? <Tooltip title={v}>{v}</Tooltip> : <span className="muted">—</span>,
          },
          {
            title: "各文件夹", dataIndex: "folder_scores",
            render: (cs: EvalRun["folder_scores"]) => {
              const e = Object.entries(cs || {})
              if (!e.length) return <span className="muted">—</span>
              return e.map(([name, s]) => <Tag key={name} color={scoreColor(s.avg)} style={{ fontSize: 11 }}>{name} {s.avg}</Tag>)
            },
          },
        ]}
      />

      <Modal
        title="运行评估"
        open={runOpen}
        onOk={run}
        confirmLoading={running}
        onCancel={() => setRunOpen(false)}
        okText="开始评估"
        cancelText="取消"
        destroyOnClose
      >
        <div style={{ marginBottom: 8 }}>
          评估范围:
          <Tag color="geekblue" style={{ marginLeft: 6 }}>
            {scope === "全部" ? "全部文件夹" : folders.find((f) => f.id === scope)?.name ?? scope}
          </Tag>
        </div>
        <div style={{ margin: "12px 0 6px" }}>备注(本次改了什么,便于对比效果)</div>
        <Input.TextArea
          value={note}
          onChange={(e) => setNote(e.target.value)}
          autoSize={{ minRows: 2, maxRows: 5 }}
          maxLength={200}
          showCount
          placeholder="如:血缘改递归穿透后 / 分析换 B 版 prompt / chunk size 调到 800 / 基线"
          autoFocus
        />
      </Modal>

      <Modal
        title={detail ? `运行详情 · 均分 ${detail.run.avg_score ?? "—"} · ${new Date(detail.run.created_at).toLocaleString()}` : ""}
        open={!!detail} onCancel={() => setDetail(null)} footer={null} width={920}
      >
        {detail && <RunResults run={detail.run} results={detail.results} />}
      </Modal>
    </>
  )
}

function RunResults({ run, results }: { run: EvalRun; results: EvalResult[] }) {
  const groups = useMemo(() => {
    const m: Record<string, EvalResult[]> = {}
    for (const r of results) (m[r.folder || "默认"] ??= []).push(r)
    return Object.entries(m).sort()
  }, [results])

  return (
    <div style={{ maxHeight: "65vh", overflow: "auto" }}>
      {groups.map(([folder, rs]) => {
        const cs = run.folder_scores?.[folder]
        return (
          <div key={folder} style={{ marginBottom: 12 }}>
            <div style={{ position: "sticky", top: 0, background: "#fff", padding: "6px 0", zIndex: 1 }}>
              <Tag color="geekblue">{folder}</Tag>
              {cs && <Tag color={scoreColor(cs.avg)}>文件夹均分 {cs.avg} · {cs.count} 题</Tag>}
              {cs?.recall != null && <Tag color="blue">召回 {(cs.recall * 100).toFixed(0)}% · {cs.recall_count} 题</Tag>}
            </div>
            {rs.map((r) => (
              <div key={r.id} style={{ borderBottom: "1px solid #eee", padding: "8px 0" }}>
                <div style={{ display: "flex", justifyContent: "space-between", gap: 8 }}>
                  <b style={{ flex: 1 }}>{r.question}</b>
                  {r.recall_hit != null && (
                    <Tag color={r.recall_hit ? "green" : "red"}>{r.recall_hit ? "召回✓" : "召回✗"}</Tag>
                  )}
                  <Tag color={scoreColor(r.score)}>{r.score == null ? "失败" : r.score}</Tag>
                </div>
                {r.reason && <div className="muted" style={{ fontSize: 12, margin: "4px 0" }}>裁判:{r.reason}</div>}
                {r.reference_answer && <div style={{ fontSize: 12 }}><span className="muted">参考:</span>{r.reference_answer}</div>}
                <details style={{ marginTop: 4 }}>
                  <summary style={{ cursor: "pointer", fontSize: 12, color: "#178FFF" }}>查看回答</summary>
                  <div style={{ whiteSpace: "pre-wrap", fontSize: 13, marginTop: 4 }}>{r.answer || "(空)"}</div>
                  {r.refs?.length > 0 && (
                    <div style={{ marginTop: 4 }}>
                      {r.refs.map((x) => <Tag key={x.slug} bordered={false} style={{ fontSize: 11 }}>{x.title}</Tag>)}
                    </div>
                  )}
                </details>
              </div>
            ))}
          </div>
        )
      })}
    </div>
  )
}
