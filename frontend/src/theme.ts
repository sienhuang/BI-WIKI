import { theme as antdAlgo } from "antd"
import type { ThemeConfig } from "antd"

// 参考 mtbi 配色:主色蓝 #178FFF,圆角中等,浅色仪表盘风。
export const COLORS = {
  primary: "#178FFF",
  headerFrom: "#178FFF",
  headerTo: "#259E98",
  bg: "#F2F3F5",
  bgSoft: "#F3F4FB",
  border: "#E3E4E5",
  text: "#111111",
  subText: "#8A9AAA",
}

export const antdTheme: ThemeConfig = {
  token: {
    colorPrimary: COLORS.primary,
    colorInfo: COLORS.primary,
    borderRadius: 8,
    fontFamily:
      '"PingFang SC", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
  },
  components: {
    Layout: { headerHeight: 56, headerPadding: "0 16px" },
    Menu: { itemBorderRadius: 8, itemHeight: 38 },
  },
}

/**
 * 按视口给出主题:小屏(laptop)启用 compact 算法 + 略小字号,
 * 让 antd 组件整体更紧凑,缓解"字体/间距偏大、内容被挤"。
 */
export function getTheme(compact: boolean): ThemeConfig {
  if (!compact) return antdTheme
  return {
    ...antdTheme,
    algorithm: antdAlgo.compactAlgorithm,
    token: { ...antdTheme.token, fontSize: 13 },
    components: {
      ...antdTheme.components,
      Menu: { itemBorderRadius: 8, itemHeight: 32 },
    },
  }
}
