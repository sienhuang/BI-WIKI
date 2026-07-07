import { useEffect, useState } from "react"
import {
  Tabs, Select, Input, InputNumber, Button, Tag, message, Space, Alert, Typography, Table, Popconfirm,
} from "antd"
import {
  SaveOutlined, ReloadOutlined, ThunderboltOutlined, PlusOutlined, DeleteOutlined,
} from "@ant-design/icons"
import { api } from "../api/client"
import type { PromptResolved, RecipeResolved, SourceConnection, StepsInfo } from "../api/types"
import { useStore } from "../store"

// 与后端 _DEFAULT_BUILDERS 完全对齐:按 category 分域,每个叶子 value 编码为 `category/key`。
// 全部 prompt(ingest + 问答 + 检索改写 + 评估裁判)共用一张表,均可在线改。
const PROMPT_GROUPS = [
  {
    label: "Ingest 管线(pipeline)",
    options: [
      { value: "pipeline/analysis", label: "文档分析 · system" },
      { value: "pipeline/analysis_user", label: "文档分析 · user" },
      { value: "pipeline/generation", label: "文档生成 · system" },
      { value: "pipeline/generation_user", label: "文档生成 · user" },
      { value: "pipeline/classify", label: "分类路由 · system" },
      { value: "pipeline/classify_user", label: "分类路由 · user" },
      { value: "pipeline/table_enrich", label: "表富化 · system" },
      { value: "pipeline/table_enrich_user", label: "表富化 · user" },
      { value: "pipeline/table_knowledge", label: "跨表知识 · system" },
      { value: "pipeline/table_knowledge_user", label: "跨表知识 · user" },
    ],
  },
  {
    label: "问答(chat)",
    options: [{ value: "chat/system", label: "RAG 系统提示 · system" }],
  },
  {
    label: "检索改写(search)",
    options: [
      { value: "search/rewrite", label: "查询改写 · system" },
      { value: "search/rewrite_user", label: "查询改写 · user" },
    ],
  },
  {
    label: "评估裁判(eval)",
    options: [
      { value: "eval/judge", label: "准确性裁判 · system" },
      { value: "eval/recall", label: "召回裁判 · system" },
    ],
  },
]

const RECIPE_NAMES = [
  { name: "document", label: "文档(LLM 两步)" },
  { name: "table-json", label: "表元数据 JSON" },
  { name: "chart-json", label: "指标定义 chart-index" },
]

function SourceTag({ source }: { source: "project" | "code-default" }) {
  return source === "project" ? (
    <Tag color="blue">项目覆盖</Tag>
  ) : (
    <Tag>代码默认(未覆盖)</Tag>
  )
}

function PromptEditor({ projectId }: { projectId: string }) {
  // sel 编码为 "category/key";拆开调 API。
  const [sel, setSel] = useState("pipeline/analysis")
  const [data, setData] = useState<PromptResolved | null>(null)
  const [body, setBody] = useState("")
  const [loading, setLoading] = useState(false)
  const [saving, setSaving] = useState(false)

  const split = (s: string): [string, string] => {
    const i = s.indexOf("/")
    return [s.slice(0, i), s.slice(i + 1)]
  }

  const load = (s: string) => {
    const [category, key] = split(s)
    setLoading(true)
    api
      .getPrompt(projectId, category, key)
      .then((d) => {
        setData(d)
        setBody(d.body)
      })
      .catch((e) => message.error(String(e)))
      .finally(() => setLoading(false))
  }

  useEffect(() => load(sel), [sel, projectId])

  const save = async () => {
    const [category, key] = split(sel)
    setSaving(true)
    try {
      await api.putPrompt(projectId, category, key, body)
      message.success("已保存并置为生效版本")
      load(sel)
    } catch (e) {
      message.error(String(e))
    } finally {
      setSaving(false)
    }
  }

  return (
    <div>
      <Space style={{ marginBottom: 12 }} wrap>
        <span>Prompt:</span>
        <Select
          value={sel}
          style={{ width: 280 }}
          onChange={setSel}
          options={PROMPT_GROUPS}
        />
        {data && <SourceTag source={data.source} />}
        {data && data.version > 0 && <Tag>v{data.version}</Tag>}
        <Button icon={<ReloadOutlined />} onClick={() => load(sel)} disabled={loading}>
          重载
        </Button>
        <Button type="primary" icon={<SaveOutlined />} onClick={save} loading={saving}>
          保存
        </Button>
      </Space>
      <Alert
        type="info"
        showIcon
        style={{ marginBottom: 12 }}
        message="占位变量随 prompt 不同:pipeline 用 {purpose}/{schema}/{source_filename}/{text} 等;chat 用 {context};search 改写 user 用 {context}/{query}。留空保存即覆盖;未覆盖时显示代码内置默认。"
      />
      <Input.TextArea
        value={body}
        onChange={(e) => setBody(e.target.value)}
        autoSize={{ minRows: 16, maxRows: 32 }}
        style={{ fontFamily: "monospace", fontSize: 13 }}
      />
    </div>
  )
}

function RecipeEditor({ projectId }: { projectId: string }) {
  const [name, setName] = useState("document")
  const [data, setData] = useState<RecipeResolved | null>(null)
  const [text, setText] = useState("")
  const [loading, setLoading] = useState(false)
  const [saving, setSaving] = useState(false)

  const load = (n: string) => {
    setLoading(true)
    api
      .getRecipe(projectId, n)
      .then((d) => {
        setData(d)
        setText(JSON.stringify(d.spec, null, 2))
      })
      .catch((e) => message.error(String(e)))
      .finally(() => setLoading(false))
  }

  useEffect(() => load(name), [name, projectId])

  const save = async () => {
    let spec: RecipeResolved["spec"]
    try {
      spec = JSON.parse(text)
    } catch {
      message.error("spec 不是合法 JSON")
      return
    }
    if (!Array.isArray(spec?.steps) || spec.steps.length === 0) {
      message.error("spec.steps 必须是非空数组")
      return
    }
    setSaving(true)
    try {
      await api.putRecipe(projectId, name, spec)
      message.success("已保存并置为生效版本")
      load(name)
    } catch (e) {
      message.error(String(e))
    } finally {
      setSaving(false)
    }
  }

  // 给当前 spec 里的 classify 步开启 LLM 兜底(规则不决时用小模型选路)
  const toggleClassifyLlm = () => {
    let spec: RecipeResolved["spec"]
    try {
      spec = JSON.parse(text)
    } catch {
      message.error("spec 不是合法 JSON,先修好再操作")
      return
    }
    const cls = (spec.steps || []).find((s) => s.use === "classify")
    if (!cls) {
      message.warning("当前 recipe 没有 classify 步")
      return
    }
    const on = !cls.llm_fallback
    cls.llm_fallback = on
    if (on && cls.rule_threshold == null) cls.rule_threshold = 0.8
    setText(JSON.stringify(spec, null, 2))
    message.success(on ? "已写入 llm_fallback=true(记得点保存)" : "已关闭 llm_fallback(记得点保存)")
  }

  return (
    <div>
      <Space style={{ marginBottom: 12 }} wrap>
        <span>Recipe:</span>
        <Select
          value={name}
          style={{ width: 240 }}
          onChange={setName}
          options={RECIPE_NAMES.map((r) => ({ value: r.name, label: r.label }))}
        />
        {data && <SourceTag source={data.source} />}
        {data && data.version > 0 && <Tag>v{data.version}</Tag>}
        <Button icon={<ReloadOutlined />} onClick={() => load(name)} disabled={loading}>
          重载
        </Button>
        <Button icon={<ThunderboltOutlined />} onClick={toggleClassifyLlm}>
          开关 classify LLM 兜底
        </Button>
        <Button type="primary" icon={<SaveOutlined />} onClick={save} loading={saving}>
          保存
        </Button>
      </Space>
      <Alert
        type="info"
        showIcon
        style={{ marginBottom: 12 }}
        message={
          <span>
            有序步骤,每项形如 <Typography.Text code>{`{"use": "<step>", ...cfg}`}</Typography.Text>。
            可用 step:extract / classify / analyze / generate / parse / render_tables / enrich /
            knowledge / render_metrics / persist / reviews。
          </span>
        }
        description={
          <span>
            <b>classify LLM 兜底</b>:默认关闭(只按规则:表 JSON→table-json,其余→document)。
            模糊源(md/txt 等)想让小模型选路时,给 classify 步加配置 ——{" "}
            <Typography.Text code>{`{"use":"classify","llm_fallback":true,"rule_threshold":0.8}`}</Typography.Text>。
            点上面「开关 classify LLM 兜底」可一键写入。规则置信 ≥ 阈值仍走规则、不烧 token;LLM 结果按源签名缓存。
          </span>
        }
      />
      <Input.TextArea
        value={text}
        onChange={(e) => setText(e.target.value)}
        autoSize={{ minRows: 16, maxRows: 32 }}
        style={{ fontFamily: "monospace", fontSize: 13 }}
      />
    </div>
  )
}

const CONFIG_PLACEHOLDER = `{
  "engine": "postgresql+psycopg2",
  "host": "localhost",
  "port": 5432,
  "db": "mydb",
  "user": "readonly",
  "scope": { "schemas": ["public"] }
}`

function ConnectionsManager({ projectId }: { projectId: string }) {
  const [rows, setRows] = useState<SourceConnection[]>([])
  const [loading, setLoading] = useState(false)
  const [configText, setConfigText] = useState(CONFIG_PLACEHOLDER)
  const [secretRef, setSecretRef] = useState("")
  const [creating, setCreating] = useState(false)
  const [busy, setBusy] = useState<string | null>(null)   // 正在 introspect 的连接 id

  const load = () => {
    setLoading(true)
    api
      .listConnections(projectId)
      .then(setRows)
      .catch((e) => message.error(String(e)))
      .finally(() => setLoading(false))
  }

  useEffect(load, [projectId])

  const create = async () => {
    let config: Record<string, unknown>
    try {
      config = JSON.parse(configText)
    } catch {
      message.error("连接配置不是合法 JSON")
      return
    }
    setCreating(true)
    try {
      await api.createConnection(projectId, {
        provider: "db-introspect",
        config,
        secret_ref: secretRef.trim() || null,
      })
      message.success("已新建连接")
      setSecretRef("")
      load()
    } catch (e) {
      message.error(String(e))
    } finally {
      setCreating(false)
    }
  }

  const runIntrospect = async (cid: string) => {
    setBusy(cid)
    try {
      const r = await api.introspect(projectId, cid)
      message.success(`introspect 完成:新建/变更 ${r.count} 张表,已排队 ingest`)
    } catch (e) {
      message.error(String(e))
    } finally {
      setBusy(null)
    }
  }

  const remove = async (cid: string) => {
    try {
      await api.deleteConnection(projectId, cid)
      load()
    } catch (e) {
      message.error(String(e))
    }
  }

  return (
    <div>
      <Alert
        type="info"
        showIcon
        style={{ marginBottom: 12 }}
        message="直连库读元数据当主源:连库 → 每张表归一成快照 → 建 Source 并自动 ingest 成表页(增量,未变跳过)。"
        description={
          <span>
            <b>不存明文密钥</b>:密码放服务端环境变量,这里只填变量名(secret_ref)。
            config 里也可直接给完整 <Typography.Text code>dsn</Typography.Text>(含 +driver)。
          </span>
        }
      />
      <div style={{ display: "flex", gap: 16, flexWrap: "wrap" }}>
        <div style={{ flex: "1 1 360px", minWidth: 320 }}>
          <Typography.Text strong>新建连接</Typography.Text>
          <Input.TextArea
            value={configText}
            onChange={(e) => setConfigText(e.target.value)}
            autoSize={{ minRows: 8, maxRows: 20 }}
            style={{ fontFamily: "monospace", fontSize: 13, margin: "8px 0" }}
          />
          <Input
            value={secretRef}
            onChange={(e) => setSecretRef(e.target.value)}
            placeholder="密码环境变量名,如 PG_PWD(可留空)"
            style={{ marginBottom: 8 }}
          />
          <Button type="primary" icon={<PlusOutlined />} onClick={create} loading={creating}>
            新建连接
          </Button>
        </div>
        <div style={{ flex: "2 1 420px", minWidth: 360 }}>
          <Table
            rowKey="id"
            size="small"
            loading={loading}
            dataSource={rows}
            pagination={false}
            columns={[
              {
                title: "连接",
                render: (_, c) => (
                  <span>
                    <Tag color="geekblue">{c.provider}</Tag>
                    {String((c.config as Record<string, unknown>).engine ?? "")}{" "}
                    {String((c.config as Record<string, unknown>).host ?? "")}/
                    {String((c.config as Record<string, unknown>).db ?? "")}
                    {c.secret_ref && <Tag style={{ marginLeft: 8 }}>secret:{c.secret_ref}</Tag>}
                  </span>
                ),
              },
              {
                title: "操作",
                width: 200,
                render: (_, c) => (
                  <Space>
                    <Button
                      size="small"
                      type="primary"
                      icon={<ThunderboltOutlined />}
                      loading={busy === c.id}
                      onClick={() => runIntrospect(c.id)}
                    >
                      introspect
                    </Button>
                    <Popconfirm title="删除该连接?" onConfirm={() => remove(c.id)}>
                      <Button size="small" danger icon={<DeleteOutlined />} />
                    </Popconfirm>
                  </Space>
                ),
              },
            ]}
          />
        </div>
      </div>
    </div>
  )
}

function StepReload() {
  const [info, setInfo] = useState<StepsInfo | null>(null)
  const [err, setErr] = useState<string>("")
  const [module, setModule] = useState<string>("")
  const [source, setSource] = useState("")
  const [dirty, setDirty] = useState(false)
  const [loading, setLoading] = useState(false)
  const [loadingSrc, setLoadingSrc] = useState(false)
  const [saving, setSaving] = useState(false)
  const [reloadingAll, setReloadingAll] = useState(false)

  const loadInfo = () => {
    setLoading(true)
    setErr("")
    api
      .listSteps()
      .then((d) => {
        setInfo(d)
        // 首次进入默认选第一个模块
        setModule((m) => m || d.reloadable_modules[0] || "")
      })
      .catch((e) => setErr(String(e)))
      .finally(() => setLoading(false))
  }

  useEffect(loadInfo, [])

  // 选中模块变化 → 拉源码
  const loadSource = (m: string) => {
    if (!m) return
    setLoadingSrc(true)
    api
      .getStepSource(m)
      .then((d) => {
        setSource(d.source)
        setDirty(false)
      })
      .catch((e) => message.error(String(e)))
      .finally(() => setLoadingSrc(false))
  }
  useEffect(() => loadSource(module), [module])

  const saveAndReload = async () => {
    setSaving(true)
    try {
      const r = await api.putStepSource(module, source)
      const changed = r.changed?.length ? `改动:${r.changed.join(", ")}` : ""
      const added = r.added?.length ? `新增:${r.added.join(", ")}` : ""
      message.success(`已保存并热重载 ${r.module}${changed || added ? `(${[changed, added].filter(Boolean).join(";")})` : ""}`)
      setDirty(false)
      loadInfo()
    } catch (e) {
      message.error(String(e))   // 语法错误等会原样回显
    } finally {
      setSaving(false)
    }
  }

  const reloadAll = async () => {
    setReloadingAll(true)
    try {
      const r = await api.reloadSteps("all")
      message.success(`已重载全部 step 模块(${r.reloaded?.length ?? 0} 个)`)
      loadInfo()
    } catch (e) {
      message.error(String(e))
    } finally {
      setReloadingAll(false)
    }
  }

  if (err) {
    return (
      <Alert
        type="warning"
        showIcon
        message="无法访问 step 热重载"
        description={
          <span>
            {err}
            <br />
            该功能仅管理员可用(uid 需在服务端 <Typography.Text code>ADMIN_UIDS</Typography.Text> 白名单内),
            且需 <Typography.Text code>HOT_RELOAD_ENABLED=true</Typography.Text>。
          </span>
        }
      />
    )
  }

  const moduleOptions = (info?.reloadable_modules ?? []).map((m) => {
    const n = info?.module_steps[m]?.length ?? 0
    return { value: m, label: `${m}${n ? `(${n} step)` : "(空)"}` }
  })
  const stepsInModule = info?.module_steps[module] ?? []

  return (
    <div>
      <Alert
        type="info"
        showIcon
        style={{ marginBottom: 12 }}
        message="改 step 代码 → 保存并重载即生效,无需整体重启。在途请求 drain 到旧逻辑,下一步/新请求走新代码。"
        description={
          <span>
            保存前服务端会预检语法,出错则<strong>拒绝保存、保留旧版</strong>(磁盘与注册表都不动)。
            <br />
            {/* TODO(多 worker 部署,方案待定): 此操作只作用于命中的那个进程;要全量生效需
                逐个触发或开启服务端文件自动重载。统一方案(广播重载 / 共享版本号)暂未定。
                对应后端 app/api/routes/admin.py reload_steps 的同名 TODO。 */}
            <b>多 worker 部署</b>:此操作只作用于命中的那个进程;要全量生效请开启服务端文件自动重载。
          </span>
        }
      />
      <Space style={{ marginBottom: 12 }} wrap>
        <span>模块:</span>
        <Select
          value={module || undefined}
          placeholder="选择模块"
          style={{ width: 220 }}
          onChange={setModule}
          options={moduleOptions}
        />
        <Button
          type="primary"
          icon={<SaveOutlined />}
          loading={saving}
          disabled={!module || !dirty}
          onClick={saveAndReload}
        >
          保存并重载
        </Button>
        <Button icon={<ReloadOutlined />} onClick={() => loadSource(module)} disabled={loadingSrc || !module}>
          放弃修改
        </Button>
        <Button icon={<ThunderboltOutlined />} onClick={reloadAll} loading={reloadingAll}>
          重载全部模块
        </Button>
        <Button onClick={loadInfo} disabled={loading}>
          刷新列表
        </Button>
        {dirty && <Tag color="orange">未保存</Tag>}
        {info && !info.hot_reload_enabled && <Tag color="red">接口已禁用</Tag>}
        {info && info.watch_enabled && <Tag color="green">文件自动重载已开</Tag>}
      </Space>
      <div style={{ marginBottom: 8 }}>
        <Typography.Text strong>本模块 step:</Typography.Text>{" "}
        {stepsInModule.length ? (
          stepsInModule.map((s) => (
            <Tag key={s} color="blue">
              {s}
            </Tag>
          ))
        ) : (
          <Typography.Text type="secondary">(无,保存含 @step 的函数后出现)</Typography.Text>
        )}
      </div>
      <Input.TextArea
        value={source}
        onChange={(e) => {
          setSource(e.target.value)
          setDirty(true)
        }}
        autoSize={{ minRows: 18, maxRows: 40 }}
        spellCheck={false}
        style={{ fontFamily: "monospace", fontSize: 13 }}
      />
    </div>
  )
}

function RefineManager({ projectId }: { projectId: string }) {
  const [running, setRunning] = useState(false)
  const [status, setStatus] = useState<string>("")
  const [result, setResult] = useState<string>("")
  const [limit, setLimit] = useState<number>(0)   // >0 只跑前 N(快速试跑);0=全量

  const run = async (mode: string) => {
    setRunning(true)
    setResult("")
    setStatus(mode === "governance" ? "已提交,后台扫描中…" : "已提交,LLM 处理中…")
    try {
      const job = await api.refine(projectId, mode, limit)
      // 轮询 job 直到完成/失败
      for (let i = 0; i < 600; i++) {
        await new Promise((r) => setTimeout(r, 2000))
        const j = await api.getJob(job.id)
        setStatus(j.detail || j.status)
        if (j.status === "done") {
          setResult(j.detail || "完成")
          message.success("治理扫描完成")
          break
        }
        if (j.status === "error") {
          setResult(`失败:${j.error || ""}`)
          message.error("治理扫描失败")
          break
        }
      }
    } catch (e) {
      message.error(String(e))
    } finally {
      setRunning(false)
    }
  }

  return (
    <div>
      <Alert
        type="info"
        showIcon
        style={{ marginBottom: 12 }}
        message="对已入库的全量表做二次提炼。治理扫描=纯规则零 LLM(分层待确认 / 跨环境重复 / 缺注释 / 孤儿表);知识提炼=聚类(库×分层+embedding)后逐簇 LLM 抽 concept/finding/methodology/synthesis(受 token 预算约束)。"
        description="也支持定时自动跑(后端 REFINE_SCHEDULE_ENABLED + REFINE_INTERVAL_MIN)。产出在「知识库」的 finding/concept 分类与「审阅」队列里查看。"
      />
      <Space wrap>
        <Button type="primary" icon={<ThunderboltOutlined />} loading={running} onClick={() => run("governance")}>
          运行治理扫描(规则)
        </Button>
        <Button icon={<ThunderboltOutlined />} loading={running} onClick={() => run("refine")}>
          运行知识提炼(LLM)
        </Button>
        <Button icon={<ThunderboltOutlined />} loading={running} onClick={() => run("modeling")}>
          表语义建模(NL2SQL)
        </Button>
        <Button icon={<ThunderboltOutlined />} loading={running} onClick={() => run("metric_modeling")}>
          指标建模(分析/NL2SQL)
        </Button>
        <span>限流:</span>
        <InputNumber
          min={0}
          value={limit}
          onChange={(v) => setLimit(Number(v) || 0)}
          style={{ width: 110 }}
          placeholder="0=全量"
        />
        <span className="muted">(只跑前 N 个高优先级 簇/表;0=全量)</span>
        {status && <Tag color={running ? "processing" : "default"}>{status}</Tag>}
      </Space>
      {result && (
        <Alert style={{ marginTop: 12 }} type={result.startsWith("失败") ? "error" : "success"} message={result} />
      )}
    </div>
  )
}

export default function Pipeline() {
  const { projectId } = useStore()
  if (!projectId) {
    return (
      <div className="page-card">
        <h2 style={{ marginTop: 0 }}>Pipeline 配置</h2>
        <Alert type="warning" showIcon message="请先在顶部选择一个项目。" />
      </div>
    )
  }
  return (
    <div className="page-card">
      <h2 style={{ marginTop: 0 }}>Pipeline 配置</h2>
      <p className="muted" style={{ marginTop: -4 }}>
        按项目覆盖各域 prompt(ingest / 问答 / 检索改写 / 评估裁判)与 ingest 流程(recipe)。
        优先级:项目覆盖 → 代码内置默认。改完即对下次调用生效。
      </p>
      <Tabs
        items={[
          { key: "prompts", label: "Prompts", children: <PromptEditor projectId={projectId} /> },
          { key: "recipes", label: "Recipes", children: <RecipeEditor projectId={projectId} /> },
          {
            key: "connections",
            label: "取源连接",
            children: <ConnectionsManager projectId={projectId} />,
          },
          {
            key: "refine",
            label: "知识提炼",
            children: <RefineManager projectId={projectId} />,
          },
          {
            key: "hot-reload",
            label: "Step 热重载",
            children: <StepReload />,
          },
        ]}
      />
    </div>
  )
}
