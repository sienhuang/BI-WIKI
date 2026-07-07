import { create } from "zustand"

interface AppState {
  projectId: string | null
  projectName: string | null
  setProject: (id: string, name: string) => void

  // 问答助手 UI 状态(浮窗/钉住右侧)
  assistantOpen: boolean
  assistantPinned: boolean   // true=钉到内容右侧(页面让位);false=右下角浮窗
  assistantWidth: number     // 钉住模式的列宽(可拖拽调整,内容区据此让位)
  setAssistantOpen: (v: boolean) => void
  setAssistantPinned: (v: boolean) => void
  setAssistantWidth: (w: number) => void
}

export const useStore = create<AppState>((set) => ({
  projectId: localStorage.getItem("biwiki.projectId"),
  projectName: localStorage.getItem("biwiki.projectName"),
  setProject: (id, name) => {
    localStorage.setItem("biwiki.projectId", id)
    localStorage.setItem("biwiki.projectName", name)
    set({ projectId: id, projectName: name })
  },

  assistantOpen: false,
  assistantPinned: localStorage.getItem("biwiki.assistantPinned") === "1",
  assistantWidth: Number(localStorage.getItem("biwiki.assistantWidth")) || 380,
  setAssistantOpen: (v) => set({ assistantOpen: v }),
  setAssistantPinned: (v) => {
    localStorage.setItem("biwiki.assistantPinned", v ? "1" : "0")
    set({ assistantPinned: v })
  },
  setAssistantWidth: (w) => {
    localStorage.setItem("biwiki.assistantWidth", String(w))
    set({ assistantWidth: w })
  },
}))
