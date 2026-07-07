import { create } from "zustand"

// 复刻自 mtbi features/layout/src/components/useUserAuth.ts 的 MOA SSO 流程。
// 本地 dev(VITE_AUTH_MODE!="moa")跳过登录;moa 模式走门户跳转 + token 刷新。
const AUTH_MODE = (import.meta.env.VITE_AUTH_MODE as string) ?? "moa"
const MOA_PATH = (import.meta.env.VITE_MOA_PATH as string) ?? "https://login.moa.moonton.net"
const MOA_ID = Number(import.meta.env.VITE_MOA_ID ?? 1564)
const STORE_KEY = "MOA_AUTH_INFO_biwiki"

interface AuthInfo {
  token: string
  name: string
  nick: string
  uid: string
  avatar: string
}

interface AuthState extends AuthInfo {
  mode: string
  ready: boolean
  init: () => Promise<void>
  login: () => void
  logout: () => void
}

let _token = ""
let _uid = ""
let _nick = ""
let _name = ""
export const moaHeaders = (): Record<string, string> => {
  if (AUTH_MODE !== "moa" || !_token) return {}
  // HTTP 头值只能是 ISO-8859-1;nick/name 可能含中文,统一 URL 编码,后端解码。
  return {
    "X-MOA-Token": _token,
    "X-MOA-Uid": encodeURIComponent(_uid),
    "X-MOA-Nick": encodeURIComponent(_nick),
    "X-MOA-Name": encodeURIComponent(_name),
  }
}

function getUrlParams(): Record<string, string> {
  const p: Record<string, string> = {}
  new URLSearchParams(window.location.search).forEach((v, k) => (p[k] = v))
  return p
}

export const useAuth = create<AuthState>((set, get) => ({
  mode: AUTH_MODE,
  token: "",
  name: AUTH_MODE === "moa" ? "" : "irishuang",
  nick: AUTH_MODE === "moa" ? "" : "irishuang",
  uid: "",
  avatar: "",
  ready: AUTH_MODE !== "moa", // dev 模式直接就绪

  async init() {
    if (AUTH_MODE !== "moa") {
      set({ ready: true })
      return
    }
    const loginKeys = ["token", "name", "nick", "uid"]
    let info: AuthInfo | null = JSON.parse(localStorage.getItem(STORE_KEY) || "null")

    // 门户带 token/name/nick/uid 重定向回来
    const params = getUrlParams()
    if (loginKeys.every((k) => k in params)) {
      info = {
        token: decodeURIComponent(params.token),
        name: decodeURIComponent(params.name),
        nick: decodeURIComponent(params.nick),
        uid: decodeURIComponent(params.uid),
        avatar: `${MOA_PATH}/avatar/${decodeURIComponent(params.nick)}-64.jpg`,
      }
      localStorage.setItem(STORE_KEY, JSON.stringify(info))
      // 清掉 url 里的登录参数
      window.history.replaceState({}, "", window.location.pathname)
    }

    if (!info?.token) {
      get().login()
      return
    }

    _token = info.token; _uid = info.uid; _nick = info.nick; _name = info.name
    set({ ...info })

    // 刷新 token,校验 project 匹配
    try {
      const r = await fetch(`${MOA_PATH}/api/refresh`, {
        method: "POST",
        body: JSON.stringify({ token: info.token }),
      }).then((x) => x.json())
      if (r.code === 0 && r.result?.token && String(r.result.project) === String(MOA_ID)) {
        _token = r.result.token
        const updated = { ...info, token: r.result.token }
        localStorage.setItem(STORE_KEY, JSON.stringify(updated))
        set({ token: r.result.token })
      } else {
        get().logout()
        return
      }
    } catch {
      // 网络失败保留旧 token,继续(后端会再校验)
    }
    set({ ready: true })
  },

  login() {
    const redirect = encodeURIComponent(window.location.href)
    window.location.replace(`${MOA_PATH}/login?project=${MOA_ID}&redirect=${redirect}`)
  },

  logout() {
    const token = encodeURIComponent(get().token)
    const redirect = encodeURIComponent(window.location.href)
    localStorage.removeItem(STORE_KEY)
    _token = ""
    window.location.replace(
      `${MOA_PATH}/logout?token=${token}&project=${MOA_ID}&redirect=${redirect}`
    )
  },
}))
