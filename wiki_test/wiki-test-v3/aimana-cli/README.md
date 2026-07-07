# aimana-cli

一个调用 **AIMana** 后端 API（`https://aimana-api.moontonapp.net/api/v1`）的命令行工具。
零依赖，单文件，基于 Node 内置 `fetch`（Node 18+）。

## 鉴权

默认自动复用本机已登录 AIMana 客户端的凭证：

```
~/.aimana/hook_replace/cache.json   →   { "token": "...", "projectId": "..." }
```

请求会带上 `X-Token` 和 `X-Project-Id` 两个头。也可用环境变量或命令行覆盖：

| 来源 | Token | Project Id | Base URL |
|------|-------|-----------|----------|
| 环境变量 | `AIMANA_TOKEN` | `AIMANA_PROJECT_ID` | `AIMANA_BASE` / `AIMANA_ENV=pre` |
| 命令行 | `--token` | `--project-id` | `--base` / `--pre` |

> 凭证里 token 有时效，过期后到 AIMana 客户端重新登录即可刷新 `cache.json`。

## 安装

```bash
cd aimana-cli
chmod +x aimana.mjs
# 可选：全局软链
npm link            # 之后可直接 `aimana ...`
# 或直接运行
node aimana.mjs help
```

## 命令

| 命令 | 说明 | 接口 |
|------|------|------|
| `stats` | 我的应用统计 | `GET /users/me/app-stats` |
| `mine` | 我安装/使用的应用 | `GET /users/me/apps` |
| `apps list` | 浏览应用市场 | `GET /apps` |
| `apps recommended` | 推荐应用 | `GET /apps/recommended` |
| `apps mine` | 我发布的应用 | `GET /apps/mine` |
| `apps get <id>` | 应用详情 | `GET /apps/{id}` |
| `apps versions <id>` | 版本列表 | `GET /apps/{id}/versions` |
| `apps star <id> [--off]` | 收藏 / 取消收藏 | `POST\|DELETE /apps/{id}/star` |
| `chat [问题]` | 与 cowork LLM 网关对话 | `GET /llm/configs/cowork` + `POST {gateway}/chat/completions` |
| `chat models` | 列出可用模型 | 同上 |
| `event <page_event>` | 上报客户端事件 | `POST /client/events` |
| `raw <METHOD> <path>` | 直接调任意接口 | 任意 |

### chat 对话

底层：先用 `X-Token`/`X-Project-Id` 向 `/llm/configs/cowork` 拿到网关 `base_url` + `api_key`，
再以标准 OpenAI 协议 `POST {base_url}/chat/completions`（`Authorization: Bearer`）对话。默认流式输出。

```bash
aimana chat                                    # 进入多轮交互（/model 切换, /reset 清空, /exit 退出）
aimana chat "用一句话介绍北京"                   # 单次提问，流式输出
aimana chat "翻译成英文" --model claude-opus-4-8 # 指定模型
cat report.md | aimana chat "帮我总结要点"       # 管道输入
aimana chat "写个冒泡排序" --json               # 非流式，输出 JSON

aimana chat models                             # 当前可用：qwen3.7-plus / claude-opus-4-8 / deepseek-v4-pro
```

chat 选项：`--model <m>`、`--system <提示词>`、`--temperature <t>`（部分模型如 Opus 4.8 不支持，默认不发）、`--max-tokens <n>`、`--no-stream`。

### 全局选项

- `--json` 输出原始 JSON（管道/非 TTY 下默认开启）
- `--table` 强制表格输出（即使在管道里）
- `--grep <子串>` 在结果里按 名称/Code/描述 本地过滤（比服务端 `--q` 更可靠）
- `--pre` / `--base <url>` 切换环境
- `--token` / `--project-id` 覆盖鉴权
- `--timeout <ms>`（默认 15000）、`--verbose`

## 示例

```bash
aimana stats                                   # 我的统计
aimana apps list --page-size 20                # 应用市场（表格）
aimana apps list --grep 视频                    # 本地按关键词过滤
aimana apps get 074713f5-...-2489f6            # 应用详情 JSON
aimana apps versions 074713f5-...-2489f6       # 版本列表
aimana apps star 074713f5-...-2489f6           # 收藏
aimana raw GET /users/me/app-stats --verbose   # 任意接口 + 打印请求详情
```

## 说明

- 响应封装为 `{ code, message, traceID, data }`，`code === 0` 表示成功（HTTP 仍是 200）；`code != 0` 会被当作错误。
- 列表数据在 `data.Items` / `data.Total`（PascalCase）。
- 服务端的 `--q` 搜索匹配较有限；要可靠过滤请配合 `--page-size` 拉大 + `--grep` 本地筛。
- 这是基于本机 AIMana 客户端逆向出的**内部、未公开**接口，端点与字段可能随版本变化；仅供个人在已授权范围内使用。
