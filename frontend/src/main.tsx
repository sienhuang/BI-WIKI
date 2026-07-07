import React, { useEffect, useState } from "react"
import ReactDOM from "react-dom/client"
import { BrowserRouter } from "react-router-dom"
import { ConfigProvider } from "antd"
import zhCN from "antd/locale/zh_CN"
import App from "./App"
import { getTheme } from "./theme"
import { useAuth } from "./auth"
import "antd/dist/reset.css"
import "./styles.css"

// 小屏(≤1366px,典型 laptop)用紧凑主题
const COMPACT_BP = 1366

function Root() {
  const [compact, setCompact] = useState(() => window.innerWidth <= COMPACT_BP)
  useEffect(() => {
    const onResize = () => setCompact(window.innerWidth <= COMPACT_BP)
    window.addEventListener("resize", onResize)
    return () => window.removeEventListener("resize", onResize)
  }, [])
  return (
    <ConfigProvider locale={zhCN} theme={getTheme(compact)}>
      <BrowserRouter>
        <App />
      </BrowserRouter>
    </ConfigProvider>
  )
}

// 先跑认证初始化(moa 模式可能跳转门户),就绪后再渲染。
useAuth
  .getState()
  .init()
  .finally(() => {
    ReactDOM.createRoot(document.getElementById("root")!).render(
      <React.StrictMode>
        <Root />
      </React.StrictMode>
    )
  })
