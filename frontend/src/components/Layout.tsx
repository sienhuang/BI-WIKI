import { useEffect, useState } from "react"
import { Link, useLocation, useNavigate } from "react-router-dom"
import { Dropdown, Menu, Button, message } from "antd"
import {
  BookOutlined,
  CloudUploadOutlined,
  SearchOutlined,
  ShareAltOutlined,
  PartitionOutlined,
  AuditOutlined,
  ScheduleOutlined,
  DownOutlined,
  AppstoreOutlined,
  ExperimentOutlined,
  ApiOutlined,
  IdcardOutlined,
  ConsoleSqlOutlined,
} from "@ant-design/icons"
import { LogoutOutlined, UserOutlined } from "@ant-design/icons"
import { api } from "../api/client"
import type { Project } from "../api/types"
import { useStore } from "../store"
import { useAuth } from "../auth"
import Assistant from "./Assistant"

const NAV = [
  { key: "/wiki", icon: <BookOutlined />, label: "知识库" },
  { key: "/sources", icon: <CloudUploadOutlined />, label: "来源导入" },
  { key: "/search", icon: <SearchOutlined />, label: "检索" },
  { key: "/analyze", icon: <ConsoleSqlOutlined />, label: "分析" },
  { key: "/graph", icon: <ShareAltOutlined />, label: "知识图谱" },
  { key: "/lineage", icon: <PartitionOutlined />, label: "血缘" },
  { key: "/reviews", icon: <AuditOutlined />, label: "审阅" },
  { key: "/eval", icon: <ExperimentOutlined />, label: "问答评估" },
  { key: "/pipeline", icon: <ApiOutlined />, label: "Pipeline 配置" },
  { key: "/profile", icon: <IdcardOutlined />, label: "我的画像" },
  { key: "/jobs", icon: <ScheduleOutlined />, label: "任务" },
  { key: "/projects", icon: <AppstoreOutlined />, label: "项目管理" },
]

export default function Layout({ children }: { children: React.ReactNode }) {
  const loc = useLocation()
  const navigate = useNavigate()
  const { projectId, projectName, setProject, assistantOpen, assistantPinned, assistantWidth } = useStore()
  const [projects, setProjects] = useState<Project[]>([])
  // 助手钉在右侧时,内容区让出与列宽匹配的空间,避免被遮挡
  const contentPinned = assistantOpen && assistantPinned

  useEffect(() => {
    api.listProjects().then(setProjects).catch((e) => message.error(String(e)))
  }, [])

  const projectMenu = {
    items: [
      ...projects.map((p) => ({ key: p.id, label: p.name })),
      ...(projects.length ? [{ type: "divider" as const }] : []),
      { key: "__new__", label: "➕ 新建 / 管理项目" },
    ],
    onClick: ({ key }: { key: string }) => {
      if (key === "__new__") {
        navigate("/projects")
        return
      }
      const p = projects.find((x) => x.id === key)!
      setProject(p.id, p.name)
      message.success(`已切换到「${p.name}」`)
    },
  }

  const selected = NAV.find((n) => loc.pathname.startsWith(n.key))?.key ?? "/wiki"

  return (
    <>
      <div className="app-header">
        <span className="app-logo">BI·WIKI</span>
        <Dropdown menu={projectMenu} trigger={["click"]}>
          <Button type="text" style={{ color: "#fff" }}>
            {projectName ?? "选择项目"} <DownOutlined />
          </Button>
        </Dropdown>
        <div style={{ flex: 1 }} />
        <AccountInfo />
      </div>

      <div className="app-sidebar">
        <Menu
          mode="inline"
          selectedKeys={[selected]}
          style={{ border: "none" }}
          items={NAV.map((n) => ({ key: n.key, icon: n.icon, label: n.label }))}
          onClick={({ key }) => navigate(key)}
        />
      </div>

      <div
        className="app-content"
        key="content"
        style={contentPinned ? { paddingRight: assistantWidth + 16 } : undefined}
      >
        {!projectId && loc.pathname !== "/projects" ? (
          <div className="page-card">
            <p className="muted">还没有选择项目。</p>
            <Link to="/projects">去「项目管理」创建或选择一个项目 →</Link>
          </div>
        ) : (
          children
        )}
      </div>

      {/* 全局问答助手(FAB + 浮窗/钉住) */}
      <Assistant />
    </>
  )
}

function AccountInfo() {
  const { mode, name, nick, logout } = useAuth()
  const display = name || nick || "未登录"
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 10, color: "#fff" }}>
      <UserOutlined />
      <span style={{ fontSize: 13 }}>{display}{mode !== "moa" && "(本地)"}</span>
      {mode === "moa" && (
        <Button type="text" size="small" style={{ color: "#fff" }} icon={<LogoutOutlined />} onClick={logout}>
          退出
        </Button>
      )}
    </div>
  )
}
