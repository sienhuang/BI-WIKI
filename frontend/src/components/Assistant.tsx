import { useEffect, useRef, useState } from "react"
import { Button, Tooltip } from "antd"
import {
  MessageOutlined,
  CloseOutlined,
  PushpinOutlined,
  PushpinFilled,
} from "@ant-design/icons"
import ChatPanel from "./ChatPanel"
import { useStore } from "../store"

/**
 * 全局问答助手:任意页面右下角常驻一个 FAB,点开后是问答面板。
 * 两种形态:
 *   - 浮窗(floating):右下角悬浮卡片,可拖动标题栏移动、拖右下角拉伸大小。
 *   - 钉住(pinned):贴内容区右侧成一列,主内容让出空间;拖左边缘可调列宽。
 * 几何状态:浮窗 rect 存 localStorage;钉住列宽存 store(Layout 让位也要用)。
 */

const HEADER_H = 56 // 顶部 header 高度
const MIN_W = 320
const MIN_H = 360
const FLOAT_KEY = "biwiki.assistantFloat"

type Rect = { x: number; y: number; w: number; h: number }

const clamp = (v: number, lo: number, hi: number) => Math.max(lo, Math.min(hi, v))

/**
 * 把浮窗矩形约束进当前视口:尺寸不超过视口、位置不跑到屏幕外。
 * 小屏(laptop)或换屏时,据此把持久化的旧坐标拉回可见区域,避免"看不见浮窗"。
 */
function clampRect(r: Rect): Rect {
  const maxW = Math.max(MIN_W, window.innerWidth - 16)
  const maxH = Math.max(MIN_H, window.innerHeight - HEADER_H - 16)
  const w = clamp(r.w, MIN_W, maxW)
  const h = clamp(r.h, MIN_H, maxH)
  const x = clamp(r.x, 8, Math.max(8, window.innerWidth - w - 8))
  const y = clamp(r.y, HEADER_H, Math.max(HEADER_H, window.innerHeight - h - 8))
  return { x, y, w, h }
}

function loadFloat(): Rect {
  let r: Rect | null = null
  try {
    const parsed = JSON.parse(localStorage.getItem(FLOAT_KEY) || "")
    if (parsed && typeof parsed.w === "number") r = parsed
  } catch {
    /* ignore */
  }
  if (!r) {
    // 默认尺寸随视口收敛,小屏不至于过大挡住页面
    const w = Math.min(400, window.innerWidth - 48)
    const h = Math.min(560, window.innerHeight - 120)
    r = { w, h, x: window.innerWidth - w - 24, y: window.innerHeight - h - 24 }
  }
  return clampRect(r)  // 初始即约束进视口
}

export default function Assistant() {
  const {
    assistantOpen,
    assistantPinned,
    assistantWidth,
    setAssistantOpen,
    setAssistantPinned,
    setAssistantWidth,
  } = useStore()

  const [float, setFloat] = useState<Rect>(loadFloat)
  // 拖拽会话:move=移动浮窗 / resize=拉伸浮窗 / pin=调钉住列宽
  const drag = useRef<
    | null
    | { mode: "move" | "resize"; sx: number; sy: number; orig: Rect }
    | { mode: "pin"; sx: number; orig: number }
  >(null)

  // 持久化浮窗几何
  useEffect(() => {
    localStorage.setItem(FLOAT_KEY, JSON.stringify(float))
  }, [float])

  // 打开时把浮窗拉回视口(应对换到小屏/旧坐标超界)
  useEffect(() => {
    if (assistantOpen) setFloat((f) => clampRect(f))
  }, [assistantOpen])

  // 窗口尺寸变化:浮窗重新约束进视口;钉住列宽也不超过视口 70%
  useEffect(() => {
    const onResize = () => {
      setFloat((f) => clampRect(f))
      const maxPin = Math.floor(window.innerWidth * 0.7)
      if (assistantWidth > maxPin) setAssistantWidth(maxPin)
    }
    window.addEventListener("resize", onResize)
    return () => window.removeEventListener("resize", onResize)
  }, [assistantWidth, setAssistantWidth])

  // 全局监听鼠标移动/抬起,驱动三种拖拽
  useEffect(() => {
    const onMove = (e: MouseEvent) => {
      const d = drag.current
      if (!d) return
      if (d.mode === "move") {
        const dx = e.clientX - d.sx
        const dy = e.clientY - d.sy
        setFloat((f) => ({
          ...f,
          x: clamp(d.orig.x + dx, 0, window.innerWidth - f.w),
          y: clamp(d.orig.y + dy, HEADER_H, window.innerHeight - 44),
        }))
      } else if (d.mode === "resize") {
        const dx = e.clientX - d.sx
        const dy = e.clientY - d.sy
        setFloat((f) => ({
          ...f,
          w: clamp(d.orig.w + dx, MIN_W, window.innerWidth - f.x - 8),
          h: clamp(d.orig.h + dy, MIN_H, window.innerHeight - f.y - 8),
        }))
      } else if (d.mode === "pin") {
        // 面板在右侧:向左拖左边缘 → 变宽
        const dx = e.clientX - d.sx
        setAssistantWidth(clamp(d.orig - dx, MIN_W, Math.floor(window.innerWidth * 0.7)))
      }
    }
    const onUp = () => {
      drag.current = null
      document.body.style.userSelect = ""
    }
    window.addEventListener("mousemove", onMove)
    window.addEventListener("mouseup", onUp)
    return () => {
      window.removeEventListener("mousemove", onMove)
      window.removeEventListener("mouseup", onUp)
    }
  }, [setAssistantWidth])

  const startMove = (e: React.MouseEvent) => {
    if (assistantPinned) return // 钉住时不移动
    e.preventDefault()
    drag.current = { mode: "move", sx: e.clientX, sy: e.clientY, orig: { ...float } }
    document.body.style.userSelect = "none"
  }
  const startResize = (e: React.MouseEvent) => {
    e.preventDefault()
    e.stopPropagation()
    drag.current = { mode: "resize", sx: e.clientX, sy: e.clientY, orig: { ...float } }
    document.body.style.userSelect = "none"
  }
  const startPinResize = (e: React.MouseEvent) => {
    e.preventDefault()
    drag.current = { mode: "pin", sx: e.clientX, orig: assistantWidth }
    document.body.style.userSelect = "none"
  }

  // 收起态:只显示一个悬浮按钮
  if (!assistantOpen) {
    return (
      <Tooltip title="问答助手" placement="left">
        <Button
          type="primary"
          shape="circle"
          size="large"
          className="assistant-fab"
          icon={<MessageOutlined />}
          onClick={() => setAssistantOpen(true)}
        />
      </Tooltip>
    )
  }

  const style: React.CSSProperties = assistantPinned
    ? { width: assistantWidth }
    : { left: float.x, top: float.y, width: float.w, height: float.h }

  return (
    <div className={`assistant-panel ${assistantPinned ? "pinned" : "floating"}`} style={style}>
      {/* 钉住模式:左边缘拖拽手柄(调列宽) */}
      {assistantPinned && <div className="assistant-resize-left" onMouseDown={startPinResize} />}

      <div
        className="assistant-header"
        style={{ cursor: assistantPinned ? "default" : "move" }}
        onMouseDown={startMove}
      >
        <span className="assistant-title">💬 问答助手</span>
        <div style={{ flex: 1 }} />
        <Tooltip title={assistantPinned ? "切换为浮窗" : "钉到右侧"}>
          <Button
            type="text"
            size="small"
            icon={assistantPinned ? <PushpinFilled /> : <PushpinOutlined />}
            onClick={() => setAssistantPinned(!assistantPinned)}
            onMouseDown={(e) => e.stopPropagation()}
          />
        </Tooltip>
        <Tooltip title="关闭">
          <Button
            type="text"
            size="small"
            icon={<CloseOutlined />}
            onClick={() => setAssistantOpen(false)}
            onMouseDown={(e) => e.stopPropagation()}
          />
        </Tooltip>
      </div>

      <div className="assistant-body">
        <ChatPanel />
      </div>

      {/* 浮窗模式:右下角拉伸手柄 */}
      {!assistantPinned && <div className="assistant-resize-se" onMouseDown={startResize} />}
    </div>
  )
}
