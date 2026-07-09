import { useEffect, useState } from "react"
import {
  Button, Card, Input, InputNumber, List, Modal, Form, message, Tag, Progress,
  Row, Col, Switch, Tooltip,
} from "antd"
import { PlusOutlined, CheckCircleTwoTone, ScheduleOutlined, EditOutlined } from "@ant-design/icons"
import { api } from "../api/client"
import type { Project, Usage } from "../api/types"
import { useStore } from "../store"

function pct(used: number, limit: number) {
  return limit > 0 ? Math.min(100, Math.round((used / limit) * 100)) : 0
}

export default function Projects() {
  const { projectId, setProject } = useStore()
  const [projects, setProjects] = useState<Project[]>([])
  const [usage, setUsage] = useState<Usage | null>(null)
  const [open, setOpen] = useState(false)
  const [form] = Form.useForm()

  // 编辑项目(名字 / 目标描述)
  const [editProject, setEditProject] = useState<Project | null>(null)
  const [editForm] = Form.useForm()

  const openEdit = (p: Project) => {
    setEditProject(p)
    editForm.setFieldsValue({ name: p.name, purpose_md: p.purpose_md ?? "" })
  }
  const saveEdit = async () => {
    const v = await editForm.validateFields()
    try {
      const updated = await api.updateProjectMeta(editProject!.id, {
        name: v.name?.trim(),
        purpose_md: v.purpose_md ?? "",
      })
      message.success("已保存")
      // 若改的是当前选中项目,同步顶部项目名
      if (projectId === editProject!.id) setProject(updated.id, updated.name)
      setEditProject(null)
      load()
    } catch (e) {
      message.error(String(e))
    }
  }

  // 扫描配置(定时扫 S3 前缀自动导入)
  const [scanProject, setScanProject] = useState<Project | null>(null)
  const [scanForm] = Form.useForm()

  const openScan = (p: Project) => {
    setScanProject(p)
    scanForm.setFieldsValue({
      scan_prefix: p.scan_prefix ?? "",
      scan_interval_min: p.scan_interval_min ?? 0,
    })
  }
  const saveScan = async () => {
    const v = await scanForm.validateFields()
    try {
      await api.setScanConfig(scanProject!.id, v.scan_prefix?.trim() || null, v.scan_interval_min ?? 0)
      message.success(v.scan_interval_min > 0 ? "已开启定时扫描" : "已关闭定时扫描")
      setScanProject(null)
      load()
    } catch (e) {
      message.error(String(e))
    }
  }

  const load = () => {
    api.listProjects().then(setProjects).catch((e) => message.error(String(e)))
    api.getUsage().then(setUsage).catch(() => {})
  }
  useEffect(() => {
    load()
  }, [])

  const create = async () => {
    const v = await form.validateFields()
    try {
      const p = await api.createProject(v.name, v.purpose_md ?? "", "", v.auto_ingest)
      message.success("项目已创建")
      setOpen(false)
      form.resetFields()
      setProject(p.id, p.name)
      load()
    } catch (e) {
      message.error(String(e))
    }
  }

  return (
    <div className="page-card">
      <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 16 }}>
        <h2 style={{ margin: 0 }}>项目管理</h2>
        <Button type="primary" icon={<PlusOutlined />} onClick={() => setOpen(true)}>
          新建项目
        </Button>
      </div>

      {usage && (
        <Card size="small" style={{ marginBottom: 16 }} title="我的用量 / 配额">
          <Row gutter={16}>
            <Col span={6}>
              <div className="muted">项目 {usage.projects}/{usage.limits.max_projects}</div>
              <Progress percent={pct(usage.projects, usage.limits.max_projects)} size="small" />
            </Col>
            <Col span={6}>
              <div className="muted">页面 {usage.pages}/{usage.limits.max_pages}</div>
              <Progress percent={pct(usage.pages, usage.limits.max_pages)} size="small" />
            </Col>
            <Col span={6}>
              <div className="muted">
                存储 {(usage.storage_bytes / 1048576).toFixed(1)}/
                {(usage.limits.max_storage_bytes / 1048576).toFixed(0)} MB
              </div>
              <Progress percent={pct(usage.storage_bytes, usage.limits.max_storage_bytes)} size="small" />
            </Col>
            <Col span={6}>
              <div className="muted">
                LLM {(usage.llm_chars / 10000).toFixed(1)}万 /
                {(usage.limits.max_llm_chars / 10000).toFixed(0)}万 字符
              </div>
              <Progress percent={pct(usage.llm_chars, usage.limits.max_llm_chars)} size="small" />
            </Col>
          </Row>
        </Card>
      )}

      <List
        grid={{ gutter: 16, column: 3 }}
        dataSource={projects}
        locale={{ emptyText: "还没有项目,点右上角新建一个" }}
        renderItem={(p) => (
          <List.Item>
            <Card
              hoverable
              onClick={() => {
                setProject(p.id, p.name)
                message.success(`已选择「${p.name}」`)
              }}
              title={
                <span>
                  {p.name}{" "}
                  {projectId === p.id && <CheckCircleTwoTone twoToneColor="#178FFF" />}
                </span>
              }
            >
              <div className="muted" style={{ minHeight: 40 }}>
                {p.purpose_md?.slice(0, 60) || "（无目标描述）"}
              </div>
              <div style={{ marginTop: 8 }}>
                {p.scan_interval_min ? (
                  <Tag color="blue" bordered={false}>
                    定时扫描 · 每 {p.scan_interval_min} 分钟 · {p.scan_prefix}
                  </Tag>
                ) : null}
              </div>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: 8 }}>
                <span onClick={(e) => e.stopPropagation()}>
                  <Tooltip title="修改项目名 / 目标描述">
                    <Button
                      size="small"
                      icon={<EditOutlined />}
                      style={{ marginRight: 8 }}
                      onClick={() => openEdit(p)}
                    >
                      编辑
                    </Button>
                  </Tooltip>
                  <Tooltip title="定时扫 S3 前缀,自动导入新文件">
                    <Button
                      size="small"
                      icon={<ScheduleOutlined />}
                      onClick={() => openScan(p)}
                    >
                      扫描配置
                    </Button>
                  </Tooltip>
                </span>
                <Tooltip title="开启后:上传文件即自动 ingest 生成 wiki 页">
                  <span onClick={(e) => e.stopPropagation()}>
                    <span className="muted" style={{ fontSize: 12, marginRight: 6 }}>自动生成</span>
                    <Switch
                      size="small"
                      checked={!!p.auto_ingest}
                      onChange={async (v) => {
                        await api.setAutoIngest(p.id, v)
                        message.success(v ? "已开启自动生成" : "已关闭自动生成")
                        load()
                      }}
                    />
                  </span>
                </Tooltip>
                <Tooltip title="关闭后:本项目不参与定时 glossary 词条挖掘(需全局开关已开启才生效)">
                  <span onClick={(e) => e.stopPropagation()}>
                    <span className="muted" style={{ fontSize: 12, marginRight: 6 }}>词表挖掘</span>
                    <Switch
                      size="small"
                      checked={p.glossary_mining !== false}
                      onChange={async (v) => {
                        await api.setGlossaryMining(p.id, v)
                        message.success(v ? "本项目参与词表挖掘" : "本项目已排除词表挖掘")
                        load()
                      }}
                    />
                  </span>
                </Tooltip>
              </div>
            </Card>
          </List.Item>
        )}
      />

      <Modal title="新建项目" open={open} onOk={create} onCancel={() => setOpen(false)} okText="创建">
        <Form form={form} layout="vertical">
          <Form.Item name="name" label="项目名" rules={[{ required: true }]}>
            <Input placeholder="如:大数据平台知识库" />
          </Form.Item>
          <Form.Item name="purpose_md" label="目标 / 关键问题(可选)">
            <Input.TextArea rows={3} placeholder="这个知识库要解决什么问题" />
          </Form.Item>
          <Form.Item name="auto_ingest" label="上传后自动生成(ingest)" valuePropName="checked">
            <Switch />
          </Form.Item>
        </Form>
      </Modal>

      <Modal
        title={`编辑项目 · ${editProject?.name ?? ""}`}
        open={!!editProject}
        onOk={saveEdit}
        onCancel={() => setEditProject(null)}
        okText="保存"
      >
        <Form form={editForm} layout="vertical">
          <Form.Item name="name" label="项目名" rules={[{ required: true, message: "项目名不能为空" }]}>
            <Input placeholder="如:大数据平台知识库" />
          </Form.Item>
          <Form.Item name="purpose_md" label="目标 / 描述">
            <Input.TextArea rows={4} placeholder="这个知识库要解决什么问题" />
          </Form.Item>
        </Form>
      </Modal>

      <Modal
        title={`扫描配置 · ${scanProject?.name ?? ""}`}
        open={!!scanProject}
        onOk={saveScan}
        onCancel={() => setScanProject(null)}
        okText="保存"
      >
        <p className="muted" style={{ marginTop: 0 }}>
          定时扫描对象存储(S3/MinIO)的指定前缀,自动导入新文件并生成 wiki 页。
        </p>
        <Form form={scanForm} layout="vertical">
          <Form.Item
            name="scan_prefix"
            label="扫描前缀(S3 路径)"
            extra="如 incoming/projectX/(留空则不扫描)"
          >
            <Input placeholder="incoming/projectX/" />
          </Form.Item>
          <Form.Item name="scan_interval_min" label="扫描间隔(分钟,0 = 关闭)">
            <InputNumber min={0} max={1440} style={{ width: 160 }} />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  )
}
