import { useEffect, useState } from "react"
import { Button, Card, Input, Space, Tag, Alert, message, Typography, Empty, Segmented, Tooltip, Table, Switch, Select } from "antd"
import {
  ConsoleSqlOutlined, CopyOutlined, CheckCircleOutlined, WarningOutlined,
  SearchOutlined, ReadOutlined, SafetyCertificateOutlined, FlagOutlined,
  QuestionCircleOutlined, BranchesOutlined, ThunderboltOutlined, BulbOutlined, PlayCircleOutlined,
} from "@ant-design/icons"
import { api } from "../api/client"
import type { AgentSkillMeta, SqlSuggestion, AgentStep, ExecutionResult } from "../api/types"
import { useStore } from "../store"

const { TextArea } = Input

type Mode = "chain" | "agent"

// action → 展示元数据(图标 / 颜色 / 中文名)。未知 action 兜底。
const ACTION_META: Record<string, { icon: React.ReactNode; color: string; label: string }> = {
  search_tables: { icon: <SearchOutlined />, color: "geekblue", label: "检索候选表" },
  get_table_semantics: { icon: <ReadOutlined />, color: "cyan", label: "读取表语义" },
  validate_sql: { icon: <SafetyCertificateOutlined />, color: "gold", label: "校验 SQL" },
  run_sql: { icon: <PlayCircleOutlined />, color: "purple", label: "执行 SQL" },
  finalize: { icon: <FlagOutlined />, color: "green", label: "产出 SQL" },
  "(parse_error)": { icon: <WarningOutlined />, color: "red", label: "解析失败" },
}
const actionMeta = (a: string) =>
  ACTION_META[a] ?? { icon: <QuestionCircleOutlined />, color: "default", label: a || "未知" }

// M1:执行结果——成功给数据表格 + 元信息;失败给错误提示
function ExecutionView({ exec }: { exec: ExecutionResult }) {
  if (!exec.ok) {
    // 未开启执行开关是"预期内不跑",用普通提示;真报错才 error
    const disabled = exec.error.includes("未开启")
    return (
      <Alert
        type={disabled ? "info" : "error"}
        showIcon
        message={disabled ? "未执行(执行开关关闭)" : "执行失败"}
        description={exec.error}
      />
    )
  }
  const columns = exec.columns.map((c, i) => ({
    title: c, dataIndex: String(i), key: String(i),
    render: (val: unknown) => (val === null || val === undefined ? "—" : String(val)),
  }))
  const data = exec.rows.map((r, ri) => {
    const row: Record<string, unknown> = { key: ri }
    r.forEach((cell, ci) => { row[String(ci)] = cell })
    return row
  })
  return (
    <Card
      size="small"
      title={<Space><CheckCircleOutlined style={{ color: "#52c41a" }} />查询结果（{exec.row_count} 行）</Space>}
      extra={
        <Space size={4} className="muted" style={{ fontSize: 12 }}>
          <Tag>{exec.engine}</Tag>
          {exec.query_id && <span title={exec.query_id}>Query {exec.query_id.slice(0, 8)}</span>}
          <span>{exec.elapsed_s}s</span>
          {exec.truncated && <Tag color="orange">已截断</Tag>}
        </Space>
      }
    >
      {exec.truncated && (
        <Alert
          type="warning"
          showIcon
          banner
          message={`结果超过上限已截断到 ${exec.row_count} 行,结论可能不完整`}
          style={{ marginBottom: 8 }}
        />
      )}
      <Table
        columns={columns}
        dataSource={data}
        size="small"
        scroll={{ x: true }}
        pagination={data.length > 20 ? { pageSize: 20, size: "small" } : false}
      />
    </Card>
  )
}

// agent 模式:把 ReAct 每一步渲染成一条竖排轨迹
function StepsTrace({ steps }: { steps: AgentStep[] }) {
  return (
    <Space direction="vertical" style={{ width: "100%" }} size={8}>
      {steps.map((s) => {
        const m = actionMeta(s.action)
        return (
          <div key={s.step} style={{ borderLeft: "2px solid #f0f0f0", paddingLeft: 12 }}>
            <Space size={6} wrap>
              <span className="muted" style={{ fontSize: 12 }}>#{s.step}</span>
              <Tag color={m.color} icon={m.icon}>{m.label}</Tag>
            </Space>
            {s.thought && (
              <div style={{ fontSize: 13, marginTop: 2 }}>{s.thought}</div>
            )}
            {s.action_input && Object.keys(s.action_input).length > 0 && s.action !== "finalize" && (
              <div className="muted" style={{ fontSize: 12, marginTop: 2, wordBreak: "break-word" }}>
                入参:{JSON.stringify(s.action_input)}
              </div>
            )}
            {s.observation && (
              <div className="muted" style={{ fontSize: 12, marginTop: 2 }}>
                观察:{s.observation}
              </div>
            )}
            {s.raw && (
              <div className="muted" style={{ fontSize: 12, marginTop: 2, wordBreak: "break-word" }}>
                原始输出:{s.raw}
              </div>
            )}
          </div>
        )
      })}
    </Space>
  )
}

export default function Analyze() {
  const { projectId } = useStore()
  const [question, setQuestion] = useState("")
  const [mode, setMode] = useState<Mode>("chain")
  const [execute, setExecute] = useState(false)
  const [skills, setSkills] = useState<AgentSkillMeta[]>([])
  const [skillId, setSkillId] = useState("auto")
  const [loading, setLoading] = useState(false)
  const [res, setRes] = useState<SqlSuggestion | null>(null)

  useEffect(() => {
    if (!projectId) { setSkills([]); return }
    api.listAgentSkills(projectId).then(setSkills).catch(() => setSkills([]))
  }, [projectId])

  const ask = async () => {
    if (!projectId) return
    const q = question.trim()
    if (!q) {
      message.warning("请输入分析问题")
      return
    }
    setLoading(true)
    setRes(null)
    try {
      setRes(await api.agentAsk(projectId, q, mode, execute, undefined, skillId))
    } catch (e) {
      message.error(String(e))
    } finally {
      setLoading(false)
    }
  }

  const copySql = () => {
    if (res?.sql) {
      navigator.clipboard.writeText(res.sql)
      message.success("已复制 SQL")
    }
  }

  const v = res?.validation
  // 后端未执行时 execution 是空对象;有 executed_sql/ok 字段才算真跑过
  const exec = res?.execution && Object.keys(res.execution).length > 0 ? res.execution : null

  return (
    <div className="page-card">
      <Space style={{ marginBottom: 8, width: "100%", justifyContent: "space-between" }}>
        <Space>
          <ConsoleSqlOutlined />
          <h2 style={{ margin: 0 }}>分析(SQL 建议)</h2>
        </Space>
        <Space size="middle">
          <Tooltip title="开启后会真跑生成的只读 SQL(经静态校验+LIMIT/超时护栏)并基于真实数字作答;关闭则只出候选 SQL">
            <Space size={6}>
              <Switch
                checked={execute}
                onChange={setExecute}
                checkedChildren={<PlayCircleOutlined />}
                size="small"
              />
              <span style={{ fontSize: 13 }}>自动执行</span>
            </Space>
          </Tooltip>
          <Tooltip
            title={
              mode === "chain"
                ? "固定链路:接地→生成→校验,一次成型,最可控"
                : "Agent:自己找表/看语义/校验/执行/自我纠错,多轮推理(可看每步)"
            }
          >
            <Segmented
              value={mode}
              onChange={(v) => setMode(v as Mode)}
              options={[
                { value: "chain", label: "固定链路", icon: <BranchesOutlined /> },
                { value: "agent", label: "Agent 循环", icon: <ThunderboltOutlined /> },
              ]}
            />
          </Tooltip>
        </Space>
      </Space>
      <p className="muted" style={{ marginTop: 0, fontSize: 12 }}>
        用自然语言问一个数据问题,系统据知识库表语义生成候选 SQL 与口径解释。
        默认<b>只生成、不执行</b>;开启只读执行后(需通过静态校验)会跑数并基于真实数字作答。
      </p>

      {mode === "agent" && (
        <Space style={{ marginBottom: 12 }} wrap>
          <span className="muted">分析 Skill:</span>
          <Select
            size="small"
            style={{ minWidth: 240 }}
            value={skillId}
            onChange={setSkillId}
            options={[
              { value: "auto", label: "自动选择 Skill" },
              { value: "none", label: "不使用 Skill（通用 Loop）" },
              ...skills.map((skill) => ({
                value: skill.id,
                label: `${skill.name} · v${skill.version}`,
                title: skill.description,
              })),
            ]}
          />
          <Tooltip title="自动模式按问题触发词确定性匹配；没有命中时退化为通用 Loop。">
            <QuestionCircleOutlined className="muted" />
          </Tooltip>
        </Space>
      )}

      <Space.Compact style={{ width: "100%", marginBottom: 16 }}>
        <TextArea
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="例:最近 7 天 无尽对决 每天有多少人登录"
          autoSize={{ minRows: 2, maxRows: 4 }}
          onPressEnter={(e) => {
            if (!e.shiftKey) {
              e.preventDefault()
              ask()
            }
          }}
        />
        <Button type="primary" loading={loading} onClick={ask} style={{ height: "auto" }}>
          {execute ? "生成并执行" : "生成 SQL"}
        </Button>
      </Space.Compact>

      {res?.mode === "agent" && res.skill && (
        <Alert
          style={{ marginBottom: 16 }}
          type={res.skill.matched ? "success" : res.skill.reason === "no_match" ? "warning" : "info"}
          showIcon
          message={
            res.skill.matched
              ? <Space>本次已使用 Skill <Tag color="purple">{res.skill.name} · v{res.skill.version}</Tag></Space>
              : res.skill.reason === "disabled"
                ? "本次未使用 Skill（手动选择了通用 Loop）"
                : "自动路由未命中 Skill，本次使用通用 Loop"
          }
          description={
            res.skill.matched
              ? `${res.skill.selection === "auto" ? "自动命中" : "显式选择"} · ${res.skill.description ?? ""}`
              : res.skill.reason === "disabled"
                ? "分析过程没有注入任何专业 Skill 方法。"
                : "当前问题没有匹配到已注册 Skill，Agent 仍会使用通用 ReAct 流程继续分析。"
          }
        />
      )}

      {res && !res.grounded && (
        <Space direction="vertical" style={{ width: "100%" }} size="middle">
          <Alert
            type="warning"
            showIcon
            message="未接地:没检索到相关的表"
            description={res.explanation}
          />
          {res.mode === "agent" && res.steps.length > 0 && (
            <Card size="small" title={<Space><ThunderboltOutlined />推理步骤（{res.steps.length} 步）</Space>}>
              <StepsTrace steps={res.steps} />
            </Card>
          )}
        </Space>
      )}

      {res && res.grounded && (
        <Space direction="vertical" style={{ width: "100%" }} size="middle">
          {/* 回答(M1 执行后基于真实数字;是整个页面的"结论") */}
          {res.answer && (
            <Card
              size="small"
              title={<Space><BulbOutlined style={{ color: "#faad14" }} />回答</Space>}
              styles={{ header: { background: "#fffbe6" } }}
            >
              <Typography.Paragraph style={{ marginBottom: 0, whiteSpace: "pre-wrap", fontSize: 15 }}>
                {res.answer}
              </Typography.Paragraph>
            </Card>
          )}

          {/* 执行结果(M1) */}
          {exec && <ExecutionView exec={exec} />}

          {/* Agent 推理步骤(agent 模式) */}
          {res.mode === "agent" && res.steps.length > 0 && (
            <Card size="small" title={<Space><ThunderboltOutlined />推理步骤（{res.steps.length} 步）</Space>}>
              <StepsTrace steps={res.steps} />
            </Card>
          )}

          {/* 校验状态 —— agent 没产出最终 SQL 时,别用「校验失败」吓人,说清真实情况 */}
          {res.mode === "agent" && !res.sql ? (
            <Alert
              type="warning"
              showIcon
              message="Agent 未产出最终 SQL"
              description="agent 没有走到「产出 SQL」这一步——可能步数用尽、执行失败后放弃、或未按协议输出。请看上方执行结果(若有报错)与下方推理步骤定位。"
            />
          ) : (
            <Alert
              type={v?.ok ? "success" : "error"}
              showIcon
              icon={v?.ok ? <CheckCircleOutlined /> : <WarningOutlined />}
              message={v?.ok ? "静态校验通过(只读 + 表都在语义层内)" : "静态校验未通过,请谨慎核对"}
              description={
                <Space direction="vertical" size={2}>
                  <span>
                    只读 {v?.read_only ? "✓" : "✗"} · 含 LIMIT {v?.has_limit ? "✓" : "—"}
                    {v?.unknown_tables?.length ? ` · 未知表:${v.unknown_tables.join("、")}` : ""}
                  </span>
                  {v?.notes?.map((n, i) => (
                    <span key={i} className="muted" style={{ fontSize: 12 }}>· {n}</span>
                  ))}
                </Space>
              }
            />
          )}

          {/* SQL(没产出就不显示这张卡) */}
          {res.sql && (
            <Card
              size="small"
              title="候选 SQL"
              extra={<Button size="small" icon={<CopyOutlined />} onClick={copySql}>复制</Button>}
            >
              <pre style={{
                margin: 0, whiteSpace: "pre-wrap", wordBreak: "break-word",
                fontFamily: "ui-monospace, SFMono-Regular, Menlo, monospace", fontSize: 13,
              }}>
                {res.sql}
              </pre>
            </Card>
          )}

          {/* 解释 */}
          {res.explanation && (
            <Card size="small" title="口径 / 解释">
              <Typography.Paragraph style={{ marginBottom: 0, whiteSpace: "pre-wrap" }}>
                {res.explanation}
              </Typography.Paragraph>
            </Card>
          )}

          {/* 接地的表 */}
          <Card size="small" title="接地用到的表">
            <Space wrap>
              {res.tables.map((t) => (
                <Tag key={t.slug} color={t.has_semantics ? "blue" : "default"}>
                  {t.slug}
                  {!t.has_semantics && " (无语义模型)"}
                </Tag>
              ))}
            </Space>
            {res.rewritten_query && res.rewritten_query !== res.question && (
              <div className="muted" style={{ fontSize: 12, marginTop: 8 }}>
                检索改写:{res.rewritten_query}
              </div>
            )}
          </Card>
        </Space>
      )}

      {!res && !loading && (
        <Empty description="输入问题,生成候选 SQL" style={{ marginTop: 40 }} />
      )}
    </div>
  )
}
