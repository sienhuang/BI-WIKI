#!/usr/bin/env node
// aimana - 一个调用 AIMana 后端 API 的命令行工具
//
// 鉴权：默认从 ~/.aimana/hook_replace/cache.json 读取 X-Token / X-Project-Id
// 可用环境变量覆盖：AIMANA_TOKEN, AIMANA_PROJECT_ID, AIMANA_BASE
//
// 用法见 `aimana help`

import fs from 'node:fs'
import os from 'node:os'
import path from 'node:path'

const PROD_BASE = 'https://aimana-api.moontonapp.net/api/v1'
const PRE_BASE = 'https://pre-aimana-api.moontonapp.net/api/v1'
const CACHE_PATH = path.join(os.homedir(), '.aimana', 'hook_replace', 'cache.json')

// ---------- 颜色 ----------
const useColor = process.stdout.isTTY && !process.env.NO_COLOR
const c = (code) => (s) => (useColor ? `\x1b[${code}m${s}\x1b[0m` : String(s))
const dim = c('2')
const bold = c('1')
const red = c('31')
const green = c('32')
const yellow = c('33')
const cyan = c('36')

function die(msg, code = 1) {
  process.stderr.write(red('错误: ') + msg + '\n')
  process.exit(code)
}

// ---------- 鉴权 ----------
function loadAuth(flags) {
  let token = flags.token || process.env.AIMANA_TOKEN || ''
  let projectId = flags['project-id'] || process.env.AIMANA_PROJECT_ID || ''

  if ((!token || !projectId) && fs.existsSync(CACHE_PATH)) {
    try {
      const cache = JSON.parse(fs.readFileSync(CACHE_PATH, 'utf8'))
      token ||= cache.token ? String(cache.token) : ''
      projectId ||= cache.projectId != null ? String(cache.projectId) : ''
    } catch (e) {
      die(`读取鉴权缓存失败 (${CACHE_PATH}): ${e.message}`)
    }
  }
  if (!token || !projectId) {
    die(
      `缺少鉴权信息。请确保 AIMana 已登录（${CACHE_PATH} 存在），\n` +
        `或设置环境变量 AIMANA_TOKEN / AIMANA_PROJECT_ID，或用 --token / --project-id 传入。`
    )
  }
  return { token, projectId }
}

function baseUrl(flags) {
  if (flags.base) return flags.base.replace(/\/$/, '')
  if (flags.pre || process.env.AIMANA_ENV === 'pre') return PRE_BASE
  return (process.env.AIMANA_BASE || PROD_BASE).replace(/\/$/, '')
}

// ---------- HTTP ----------
async function request(method, endpoint, { flags, query, body } = {}) {
  const auth = loadAuth(flags)
  const base = baseUrl(flags)
  const url = new URL(base + (endpoint.startsWith('/') ? endpoint : '/' + endpoint))
  if (query) {
    for (const [k, v] of Object.entries(query)) {
      if (v !== undefined && v !== null && v !== '') url.searchParams.set(k, v)
    }
  }

  const headers = {
    Accept: 'application/json',
    'X-Token': auth.token,
    'X-Project-Id': auth.projectId,
  }
  const init = { method, headers }
  if (body !== undefined) {
    headers['Content-Type'] = 'application/json'
    init.body = typeof body === 'string' ? body : JSON.stringify(body)
  }

  if (flags.verbose) {
    process.stderr.write(dim(`→ ${method} ${url}\n`))
    if (init.body) process.stderr.write(dim(`  body: ${init.body}\n`))
  }

  const ctrl = new AbortController()
  const timeout = setTimeout(() => ctrl.abort(), Number(flags.timeout || 15000))
  let res
  try {
    res = await fetch(url, { ...init, signal: ctrl.signal })
  } catch (e) {
    if (e.name === 'AbortError') die('请求超时')
    die(`网络请求失败: ${e.message}`)
  } finally {
    clearTimeout(timeout)
  }

  const text = await res.text()
  let json
  try {
    json = text ? JSON.parse(text) : null
  } catch {
    json = null
  }

  if (!res.ok) {
    const m = json?.message || json?.msg || text || res.statusText
    die(`HTTP ${res.status}: ${m}`)
  }
  // 业务封装：{ code, message, traceID, data }；code === 0 表示成功（HTTP 仍是 200）
  if (json && typeof json === 'object' && json.code != null && json.code !== 0) {
    die(`接口返回失败 (code=${json.code}): ${json.message || json.msg || '未知错误'}`)
  }
  return json
}

// 取出业务数据负载
function payload(json) {
  if (json && typeof json === 'object' && 'data' in json) return json.data
  return json
}

// ---------- LLM / chat ----------
// 拉取公共 LLM 网关配置（base_url / api_key / 可用模型）
async function getLlmConfig(flags, type = 'cowork') {
  const json = await request('GET', `/llm/configs/${enc(type)}`, { flags })
  const data = payload(json)
  const raw = data && typeof data === 'object' && 'data' in data ? data.data : data
  const apiKey = (raw?.api_key || '').trim()
  const baseUrl = (raw?.base_url || '').trim()
  if (!apiKey || !baseUrl) die(`未取到有效的 LLM 配置 (type=${type})`)
  const models = Array.isArray(raw?.models)
    ? raw.models.map((m) => ({ value: m.value, label: m.label, available: m.user_available }))
    : []
  return { apiKey, baseUrl, model: raw?.model || '', models, type: raw?.type || type }
}

// 调用 OpenAI 兼容的 chat/completions；stream 时回调 onDelta(textChunk)
async function chatCompletion({ cfg, model, messages, flags, stream, onDelta }) {
  const url = new URL('chat/completions', cfg.baseUrl.endsWith('/') ? cfg.baseUrl : cfg.baseUrl + '/').toString()
  const body = { model, messages, stream: !!stream }
  // 仅在显式指定时发送 temperature（部分模型如 Opus 4.8 不接受该参数）
  if (flags.temperature !== undefined) body.temperature = Number(flags.temperature)
  if (flags['max-tokens'] !== undefined) body.max_tokens = Number(flags['max-tokens'])

  if (flags.verbose) process.stderr.write(dim(`→ POST ${url}  model=${model} stream=${!!stream}\n`))

  const ctrl = new AbortController()
  const timeout = setTimeout(() => ctrl.abort(), Number(flags.timeout || 120000))
  let res
  try {
    res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${cfg.apiKey}` },
      body: JSON.stringify(body),
      signal: ctrl.signal,
    })
  } catch (e) {
    clearTimeout(timeout)
    if (e.name === 'AbortError') die('对话请求超时')
    die(`对话请求失败: ${e.message}`)
  }

  if (!res.ok) {
    clearTimeout(timeout)
    const t = await res.text().catch(() => '')
    die(`HTTP ${res.status}: ${t.slice(0, 500) || res.statusText}`)
  }

  if (!stream) {
    clearTimeout(timeout)
    const j = await res.json()
    return j?.choices?.[0]?.message?.content ?? ''
  }

  // 解析 SSE 流
  let full = ''
  let buf = ''
  const decoder = new TextDecoder()
  for await (const chunk of res.body) {
    buf += decoder.decode(chunk, { stream: true })
    let idx
    while ((idx = buf.indexOf('\n')) !== -1) {
      const line = buf.slice(0, idx).trim()
      buf = buf.slice(idx + 1)
      if (!line.startsWith('data:')) continue
      const payloadStr = line.slice(5).trim()
      if (payloadStr === '[DONE]') continue
      try {
        const obj = JSON.parse(payloadStr)
        const delta = obj?.choices?.[0]?.delta?.content
        if (delta) {
          full += delta
          onDelta?.(delta)
        }
      } catch {
        /* 忽略非 JSON 行 */
      }
    }
  }
  clearTimeout(timeout)
  return full
}

// ---------- 输出 ----------
function output(json, flags, columns) {
  const wantJson = flags.json || (!process.stdout.isTTY && !flags.table)
  if (wantJson) {
    process.stdout.write(JSON.stringify(payload(json), null, 2) + '\n')
    return
  }
  const data = payload(json)
  let list = Array.isArray(data) ? data : data?.Items || data?.items || data?.list || data?.List
  if (Array.isArray(list) && flags.grep) {
    const kw = String(flags.grep).toLowerCase()
    list = list.filter((r) =>
      [r.Name, r.Code, r.Description, r.name, r.code].some(
        (v) => typeof v === 'string' && v.toLowerCase().includes(kw)
      )
    )
  }
  if (Array.isArray(list) && columns) {
    printTable(list, columns)
    const total = flags.grep ? list.length : data?.Total ?? data?.total ?? list.length
    process.stderr.write(dim(`\n共 ${total} 条，本页 ${list.length} 条\n`))
  } else {
    process.stdout.write(JSON.stringify(data, null, 2) + '\n')
  }
}

function printTable(rows, columns) {
  if (rows.length === 0) {
    process.stdout.write(dim('（无数据）\n'))
    return
  }
  const get = (row, col) => {
    const v = col.get ? col.get(row) : row[col.key]
    return v === undefined || v === null ? '' : String(v)
  }
  const widths = columns.map((col) =>
    Math.max(dispWidth(col.label), ...rows.map((r) => dispWidth(get(r, col))))
  )
  const header = columns.map((col, i) => bold(pad(col.label, widths[i]))).join('  ')
  process.stdout.write(header + '\n')
  process.stdout.write(dim(columns.map((_, i) => '─'.repeat(widths[i])).join('  ')) + '\n')
  for (const row of rows) {
    process.stdout.write(columns.map((col, i) => pad(get(row, col), widths[i])).join('  ') + '\n')
  }
}

const stripAnsi = (s) => s.replace(/\x1b\[[0-9;]*m/g, '')
// 显示宽度：CJK 全角字符算 2 列
function dispWidth(s) {
  const plain = stripAnsi(s)
  let w = 0
  for (const ch of plain) {
    const cp = ch.codePointAt(0)
    const wide =
      (cp >= 0x1100 && cp <= 0x115f) || // Hangul Jamo
      (cp >= 0x2e80 && cp <= 0xa4cf) || // CJK 部首 .. 彝文
      (cp >= 0xac00 && cp <= 0xd7a3) || // Hangul 音节
      (cp >= 0xf900 && cp <= 0xfaff) || // CJK 兼容
      (cp >= 0xfe30 && cp <= 0xfe4f) || // CJK 兼容形式
      (cp >= 0xff00 && cp <= 0xff60) || // 全角 ASCII
      (cp >= 0xffe0 && cp <= 0xffe6) ||
      (cp >= 0x1f300 && cp <= 0x1faff) // emoji
    w += wide ? 2 : 1
  }
  return w
}
function pad(s, w) {
  return s + ' '.repeat(Math.max(0, w - dispWidth(s)))
}

// ---------- 参数解析 ----------
function parseArgs(argv) {
  const positional = []
  const flags = {}
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i]
    if (a.startsWith('--')) {
      const eq = a.indexOf('=')
      if (eq !== -1) {
        flags[a.slice(2, eq)] = a.slice(eq + 1)
      } else {
        const key = a.slice(2)
        const next = argv[i + 1]
        if (next === undefined || next.startsWith('--')) {
          flags[key] = true
        } else {
          flags[key] = next
          i++
        }
      }
    } else {
      positional.push(a)
    }
  }
  return { positional, flags }
}

// ---------- 命令 ----------
const commands = {
  async stats(_args, flags) {
    const json = await request('GET', '/users/me/app-stats', { flags })
    output(json, flags)
  },

  apps: {
    async list(args, flags) {
      const json = await request('GET', '/apps', {
        flags,
        query: {
          q: flags.q,
          category: flags.category,
          page: flags.page || 1,
          pageSize: flags.pageSize || flags['page-size'] || 20,
          sort: flags.sort,
          order: flags.order,
        },
      })
      output(json, flags, APP_COLUMNS)
    },
    async recommended(_args, flags) {
      const json = await request('GET', '/apps/recommended', { flags })
      output(json, flags, APP_COLUMNS)
    },
    async mine(_args, flags) {
      const json = await request('GET', '/apps/mine', { flags })
      output(json, flags, APP_COLUMNS)
    },
    async get(args, flags) {
      const id = need(args[0], 'app id')
      const json = await request('GET', `/apps/${enc(id)}`, { flags })
      output(json, flags)
    },
    async versions(args, flags) {
      const id = need(args[0], 'app id')
      const json = await request('GET', `/apps/${enc(id)}/versions`, { flags })
      output(json, flags)
    },
    async star(args, flags) {
      const id = need(args[0], 'app id')
      const method = flags.off ? 'DELETE' : 'POST'
      const json = await request(method, `/apps/${enc(id)}/star`, { flags })
      process.stderr.write(green(flags.off ? '已取消收藏\n' : '已收藏\n'))
      output(json, flags)
    },
  },

  // 我安装/使用的应用
  async mine(_args, flags) {
    const json = await request('GET', '/users/me/apps', { flags })
    output(json, flags, APP_COLUMNS)
  },

  // 上报客户端事件（对应 hook 的 /client/events）
  async event(args, flags) {
    const pageEvent = need(args[0], 'page_event 名称')
    let params = []
    if (flags.params) {
      try {
        params = JSON.parse(flags.params)
      } catch {
        die('--params 必须是合法的 JSON 数组，例如 --params \'["a","b"]\'')
      }
    }
    const body = { page_event: pageEvent, params }
    if (flags.uid !== undefined) body.uid = Number(flags.uid)
    body.timestamp = flags.timestamp ? Number(flags.timestamp) : Math.floor(Date.now() / 1000)
    const json = await request('POST', '/client/events', { flags, body })
    process.stderr.write(green('事件已上报\n'))
    output(json, flags)
  },

  // 通用逃生舱：任意 METHOD + path
  async raw(args, flags) {
    const method = (need(args[0], 'HTTP 方法').toUpperCase())
    const ep = need(args[1], '路径，如 /apps')
    let body
    if (flags.data !== undefined) {
      body = flags.data === true ? '' : flags.data
      // 尝试当作 JSON，否则按原样字符串发送
      try {
        body = JSON.parse(flags.data)
      } catch {
        /* keep raw string */
      }
    }
    const json = await request(method, ep, { flags, body })
    process.stdout.write(JSON.stringify(json, null, 2) + '\n')
  },

  // 与 cowork LLM 网关对话（OpenAI 兼容）
  async chat(args, flags) {
    const cfg = await getLlmConfig(flags, flags.type || 'cowork')

    if (args[0] === 'models') {
      if (flags.json) return process.stdout.write(JSON.stringify(cfg.models, null, 2) + '\n')
      process.stdout.write(bold('可用模型') + dim(`  (网关: ${cfg.baseUrl})`) + '\n')
      for (const m of cfg.models) {
        process.stdout.write(`  ${cyan(m.value)}  ${dim(m.label || '')}\n`)
      }
      if (cfg.model) process.stderr.write(dim(`\n默认: ${cfg.model}\n`))
      return
    }

    const model = flags.model || cfg.model || cfg.models[0]?.value || 'qwen3.7-plus'
    const stream = !flags['no-stream'] && !flags.json // 默认流式（--json / --no-stream 时关）
    const messages = []
    if (flags.system) messages.push({ role: 'system', content: String(flags.system) })

    const oneShot = args.join(' ').trim()
    const stdinPiped = !process.stdin.isTTY

    // 一次性模式：命令行有问题，或从管道读 stdin
    if (oneShot || stdinPiped) {
      let content = oneShot
      if (stdinPiped) {
        const piped = await readStdin()
        content = [oneShot, piped].filter(Boolean).join('\n\n').trim()
      }
      if (!content) die('没有输入内容')
      messages.push({ role: 'user', content })
      if (flags.json) {
        const reply = await chatCompletion({ cfg, model, messages, flags, stream: false })
        process.stdout.write(JSON.stringify({ model, reply }, null, 2) + '\n')
      } else {
        const reply = await chatCompletion({
          cfg,
          model,
          messages,
          flags,
          stream,
          onDelta: (d) => process.stdout.write(d),
        })
        if (!stream) process.stdout.write(reply)
        process.stdout.write('\n')
      }
      return
    }

    // 交互模式（多轮，保留上下文）
    await chatRepl({ cfg, model, messages, flags, stream })
  },

  help(_args) {
    printHelp()
  },
}

function readStdin() {
  return new Promise((resolve) => {
    let data = ''
    process.stdin.setEncoding('utf8')
    process.stdin.on('data', (c) => (data += c))
    process.stdin.on('end', () => resolve(data))
    process.stdin.on('error', () => resolve(data))
  })
}

async function chatRepl({ cfg, model, messages, flags, stream }) {
  const readline = await import('node:readline')
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout })
  process.stderr.write(
    bold(`AIMana chat`) +
      dim(`  模型 ${model} · 网关 ${cfg.baseUrl}\n`) +
      dim(`输入消息回车发送；/model <名> 切换模型；/reset 清空上下文；/exit 退出\n\n`)
  )
  const ask = () =>
    new Promise((resolve) => rl.question(cyan('你 › '), (a) => resolve(a)))

  for (;;) {
    const line = (await ask()).trim()
    if (!line) continue
    if (line === '/exit' || line === '/quit') break
    if (line === '/reset') {
      messages.length = flags.system ? 1 : 0
      process.stderr.write(dim('（上下文已清空）\n'))
      continue
    }
    if (line.startsWith('/model')) {
      const m = line.split(/\s+/)[1]
      if (m) {
        model = m
        process.stderr.write(dim(`（已切换模型: ${model}）\n`))
      } else {
        process.stderr.write(dim(`当前模型: ${model}\n可用: ${cfg.models.map((x) => x.value).join(', ')}\n`))
      }
      continue
    }

    messages.push({ role: 'user', content: line })
    process.stdout.write(green('AI  › '))
    let reply = ''
    try {
      reply = await chatCompletion({
        cfg,
        model,
        messages,
        flags,
        stream,
        onDelta: (d) => process.stdout.write(d),
      })
      if (!stream) process.stdout.write(reply)
    } catch (e) {
      process.stdout.write('\n')
      process.stderr.write(red(`(出错: ${e.message})\n`))
      messages.pop()
      continue
    }
    process.stdout.write('\n\n')
    messages.push({ role: 'assistant', content: reply })
  }
  rl.close()
}

const APP_COLUMNS = [
  { label: 'Code', get: (r) => r.Code || r.ID || '' },
  { label: '名称', get: (r) => r.Name || '' },
  { label: '分类', get: (r) => r.Category || '' },
  { label: '版本', get: (r) => r.LatestVersion || r.InstalledVersion || '' },
  { label: '★', get: (r) => r.StarCount ?? '' },
  { label: '安装', get: (r) => r.InstallCount ?? '' },
  { label: '已装', get: (r) => (r.IsInstalled ? '✓' : '') },
]

function need(v, name) {
  if (v === undefined || v === null || v === '') die(`缺少参数: ${name}`)
  return v
}
const enc = (s) => encodeURIComponent(String(s))

// ---------- 帮助 ----------
function printHelp() {
  const t = `${bold('aimana')} - 调用 AIMana 后端 API 的命令行工具

${bold('用法')}
  aimana <命令> [子命令] [参数] [选项]

${bold('命令')}
  ${cyan('stats')}                   我的应用统计 (GET /users/me/app-stats)
  ${cyan('mine')}                    我安装/使用的应用 (GET /users/me/apps)

  ${cyan('apps list')}               浏览应用市场 (GET /apps)
      --q <kw>  --category <c>  --page <n>  --page-size <n>  --sort <f>  --order <asc|desc>
      --grep <子串>            在本页结果里按 名称/Code/描述 做本地过滤（比服务端 --q 更可靠）
  ${cyan('apps recommended')}        推荐应用
  ${cyan('apps mine')}               我发布的应用
  ${cyan('apps get <id>')}           应用详情
  ${cyan('apps versions <id>')}      应用版本列表
  ${cyan('apps star <id>')}          收藏应用（--off 取消收藏）

  ${cyan('chat [问题]')}             与 cowork LLM 网关对话（OpenAI 兼容）
      无参数进入多轮交互；也可管道输入: ${dim('cat f.md | aimana chat 总结一下')}
      --model <m>  --system <s>  --temperature <t>  --max-tokens <n>  --no-stream
  ${cyan('chat models')}             列出可用模型

  ${cyan('event <page_event>')}      上报客户端事件 (POST /client/events)
      --params '<json数组>'  --uid <n>  --timestamp <秒>
  ${cyan('raw <METHOD> <path>')}     直接调用任意接口，如: aimana raw GET /apps --data '{}'
      --data '<json或字符串>'

  ${cyan('help')}                    显示本帮助

${bold('全局选项')}
  --json                  输出原始 JSON（管道/非 TTY 下默认开启）
  --table                 强制表格输出（即使在管道中）
  --pre                   使用 pre 环境 (pre-aimana-api)
  --base <url>            自定义 API base
  --token <t>             覆盖 X-Token
  --project-id <id>       覆盖 X-Project-Id
  --timeout <ms>          请求超时（默认 15000）
  --verbose               打印请求详情

${bold('鉴权')}
  默认读取 ${dim(CACHE_PATH)}
  也可用环境变量 AIMANA_TOKEN / AIMANA_PROJECT_ID / AIMANA_BASE / AIMANA_ENV=pre

${bold('示例')}
  aimana stats
  aimana apps list --q 数据 --page 1 --page-size 10
  aimana apps get 123 --json
  aimana raw GET /users/me/stats --verbose
`
  process.stdout.write(t + '\n')
}

// ---------- 入口 ----------
async function main() {
  const argv = process.argv.slice(2)
  if (argv.length === 0 || argv[0] === '-h' || argv[0] === '--help') {
    printHelp()
    return
  }
  const { positional, flags } = parseArgs(argv)
  const [cmd, ...rest] = positional

  let handler = commands[cmd]
  let args = rest

  if (handler && typeof handler === 'object') {
    // 带子命令的命令组，如 apps <sub>
    const sub = rest[0]
    const subHandler = handler[sub]
    if (!subHandler) {
      die(`未知子命令: ${cmd} ${sub || ''}\n用 'aimana help' 查看用法`)
    }
    handler = subHandler
    args = rest.slice(1)
  }

  if (typeof handler !== 'function') {
    die(`未知命令: ${cmd}\n用 'aimana help' 查看用法`)
  }

  await handler(args, flags)
}

main().catch((e) => die(e?.stack || e?.message || String(e)))
