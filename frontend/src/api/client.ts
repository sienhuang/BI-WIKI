import type {
  ChatEvent,
  Conversation,
  AgentSkillMeta,
  EvalCriteria,
  EvalFolder,
  EvalItem,
  EvalRun,
  EvalRunDetail,
  GlossaryEnrichResult,
  GraphData,
  TableLineageResult,
  FieldLineageResult,
  RecursiveLineageRow,
  Job,
  Message,
  Page,
  PageRevision,
  IntrospectResult,
  Project,
  PromptResolved,
  RecipeResolved,
  RelatedPage,
  ReloadResult,
  SourceConnection,
  StepsInfo,
  ReviewItem,
  SearchHit,
  Source,
  Usage,
  UserProfile,
  ProfileRefineResult,
  SqlSuggestion,
} from "./types"

import { moaHeaders } from "../auth"

const BASE = "/api/v1"

async function req<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(BASE + path, {
    ...init,
    headers: { "content-type": "application/json", ...moaHeaders(), ...(init?.headers ?? {}) },
  })
  if (!res.ok) {
    let detail = res.statusText
    try {
      detail = (await res.json()).detail ?? detail
    } catch {
      /* ignore */
    }
    throw new Error(`${res.status}: ${detail}`)
  }
  return res.status === 204 ? (undefined as T) : ((await res.json()) as T)
}

export const api = {
  // ── 动态 pipeline 配置 ──
  listPromptCategories: (pid: string) =>
    req<Record<string, string[]>>(`/projects/${pid}/prompt-categories`),
  getPrompt: (pid: string, category: string, key: string) =>
    req<PromptResolved>(`/projects/${pid}/prompts/${category}/${key}`),
  putPrompt: (pid: string, category: string, key: string, body: string, notes = "") =>
    req<unknown>(`/projects/${pid}/prompts/${category}/${key}`, {
      method: "PUT",
      body: JSON.stringify({ body, notes }),
    }),
  getRecipe: (pid: string, name: string) =>
    req<RecipeResolved>(`/projects/${pid}/recipes/${name}`),
  putRecipe: (pid: string, name: string, spec: RecipeResolved["spec"]) =>
    req<unknown>(`/projects/${pid}/recipes/${name}`, {
      method: "PUT",
      body: JSON.stringify({ spec }),
    }),
  listConnections: (pid: string) =>
    req<SourceConnection[]>(`/projects/${pid}/connections`),
  createConnection: (
    pid: string,
    body: { provider?: string; config: Record<string, unknown>; secret_ref?: string | null; scan_interval_min?: number },
  ) =>
    req<SourceConnection>(`/projects/${pid}/connections`, {
      method: "POST",
      body: JSON.stringify(body),
    }),
  deleteConnection: (pid: string, cid: string) =>
    req<void>(`/projects/${pid}/connections/${cid}`, { method: "DELETE" }),
  introspect: (pid: string, cid: string) =>
    req<IntrospectResult>(`/projects/${pid}/connections/${cid}/introspect`, { method: "POST" }),

  // ── step 热重载(管理员)──
  listSteps: () => req<StepsInfo>("/admin/steps"),
  reloadSteps: (module: string) =>
    req<ReloadResult>("/admin/steps/reload", {
      method: "POST",
      body: JSON.stringify({ module }),
    }),
  getStepSource: (module: string) =>
    req<{ module: string; source: string }>(`/admin/steps/source/${module}`),
  putStepSource: (module: string, source: string) =>
    req<ReloadResult>(`/admin/steps/source/${module}`, {
      method: "PUT",
      body: JSON.stringify({ source }),
    }),

  // ── projects ──
  listProjects: () => req<Project[]>("/projects"),
  createProject: (name: string, purpose_md = "", schema_md = "", auto_ingest?: boolean) =>
    req<Project>("/projects", {
      method: "POST",
      body: JSON.stringify({ name, purpose_md, schema_md, auto_ingest }),
    }),
  getProject: (id: string) => req<Project>(`/projects/${id}`),
  setAutoIngest: (id: string, auto_ingest: boolean) =>
    req<Project>(`/projects/${id}`, {
      method: "PATCH",
      body: JSON.stringify({ auto_ingest }),
    }),
  setGlossaryMining: (id: string, glossary_mining: boolean) =>
    req<Project>(`/projects/${id}`, {
      method: "PATCH",
      body: JSON.stringify({ glossary_mining }),
    }),
  setScanConfig: (id: string, scan_prefix: string | null, scan_interval_min: number) =>
    req<Project>(`/projects/${id}`, {
      method: "PATCH",
      body: JSON.stringify({ scan_prefix, scan_interval_min }),
    }),
  updateProjectMeta: (id: string, meta: { name?: string; purpose_md?: string; schema_md?: string }) =>
    req<Project>(`/projects/${id}`, {
      method: "PATCH",
      body: JSON.stringify(meta),
    }),

  // ── usage / 配额 ──
  getUsage: () => req<Usage>("/usage"),

  // ── pages ──
  listPages: (pid: string, opts?: { type?: string; q?: string; limit?: number; offset?: number }) => {
    const q = new URLSearchParams()
    if (opts?.type) q.set("type", opts.type)
    if (opts?.q) q.set("q", opts.q)
    if (opts?.limit != null) q.set("limit", String(opts.limit))
    if (opts?.offset != null) q.set("offset", String(opts.offset))
    const qs = q.toString()
    return req<Page[]>(`/projects/${pid}/pages${qs ? `?${qs}` : ""}`)
  },
  getPage: (pid: string, slug: string) =>
    req<Page>(`/projects/${pid}/pages/${encodeURIComponent(slug)}`),
  upsertPage: (
    pid: string,
    slug: string,
    body: { type: string; title: string; body?: string; frontmatter?: any; expected_version?: number }
  ) =>
    req<Page>(`/projects/${pid}/pages/${encodeURIComponent(slug)}`, {
      method: "PUT",
      body: JSON.stringify(body),
    }),
  listRevisions: (pid: string, slug: string) =>
    req<PageRevision[]>(`/projects/${pid}/pages/${encodeURIComponent(slug)}/revisions`),
  restoreRevision: (pid: string, slug: string, version: number) =>
    req<Page>(`/projects/${pid}/pages/${encodeURIComponent(slug)}/revisions/${version}/restore`, {
      method: "POST",
    }),
  deletePage: (pid: string, slug: string) =>
    req<any>(`/projects/${pid}/pages/${encodeURIComponent(slug)}`, { method: "DELETE" }),
  // 手动保存后,经用户确认再单独建向量索引(不 bump 版本)
  indexPage: (pid: string, slug: string) =>
    req<{ slug: string; indexed: boolean }>(
      `/projects/${pid}/pages/${encodeURIComponent(slug)}/index`,
      { method: "POST" }
    ),

  // ── sources ──
  listSources: (
    pid: string,
    opts?: { limit?: number; offset?: number; filename?: string },
  ) => {
    const q = new URLSearchParams()
    if (opts?.limit != null) q.set("limit", String(opts.limit))
    if (opts?.offset != null) q.set("offset", String(opts.offset))
    if (opts?.filename) q.set("filename", opts.filename)
    const qs = q.toString()
    return req<Source[]>(`/projects/${pid}/sources${qs ? `?${qs}` : ""}`)
  },
  uploadSource: async (pid: string, file: File) => {
    const fd = new FormData()
    fd.append("file", file)
    const res = await fetch(`${BASE}/projects/${pid}/sources`, {
      method: "POST",
      body: fd,
      headers: moaHeaders(),
    })
    if (!res.ok) throw new Error(`${res.status}: ${(await res.json()).detail ?? res.statusText}`)
    return (await res.json()) as Source
  },
  sourceText: (pid: string, sid: string) =>
    req<{ text: string; filename: string }>(`/projects/${pid}/sources/${sid}/text`),
  ingest: (pid: string, sid: string) =>
    req<Job>(`/projects/${pid}/sources/${sid}/ingest`, { method: "POST" }),

  // ── 知识库二次提炼 ──(limit>0 只跑前 N 个高优先级 簇/表,快速试跑)
  refine: (pid: string, mode = "governance", limit = 0) =>
    req<Job>(`/projects/${pid}/refine?mode=${mode}&limit=${limit}`, { method: "POST" }),

  // ── jobs ──
  getJob: (jid: string) => req<Job>(`/jobs/${jid}`),
  listJobs: (pid: string, opts?: { limit?: number; offset?: number }) => {
    const q = new URLSearchParams()
    if (opts?.limit != null) q.set("limit", String(opts.limit))
    if (opts?.offset != null) q.set("offset", String(opts.offset))
    const qs = q.toString()
    return req<Job[]>(`/projects/${pid}/jobs${qs ? `?${qs}` : ""}`)
  },

  // ── reviews ──
  listReviews: (pid: string, status?: string) =>
    req<ReviewItem[]>(`/projects/${pid}/reviews${status ? `?status=${status}` : ""}`),
  resolveReview: (pid: string, rid: string, action: string) =>
    req<{ review: ReviewItem; created_slug: string | null }>(
      `/projects/${pid}/reviews/${rid}/resolve`,
      { method: "POST", body: JSON.stringify({ action }) }
    ),
  // glossary 词条补库映射:apply=false 预览;apply=true 写入(slugs 非空则只写勾选的)
  enrichGlossary: (pid: string, apply: boolean, slugs?: string[]) =>
    req<GlossaryEnrichResult>(
      `/projects/${pid}/glossary/enrich?apply=${apply}`,
      { method: "POST", body: slugs ? JSON.stringify({ slugs }) : undefined }
    ),

  // ── search ──
  search: (pid: string, query: string, limit = 10) =>
    req<SearchHit[]>(`/projects/${pid}/search`, {
      method: "POST",
      body: JSON.stringify({ query, limit }),
    }),

  // ── graph ──
  graph: (pid: string, focus?: string, depth = 1) =>
    req<GraphData>(
      `/projects/${pid}/graph?depth=${depth}${focus ? `&focus=${encodeURIComponent(focus)}` : ""}`
    ),
  related: (pid: string, slug: string, k = 10) =>
    req<RelatedPage[]>(`/projects/${pid}/pages/${encodeURIComponent(slug)}/related?k=${k}`),

  // ── 血缘 ──
  tableLineage: (pid: string, name: string, refresh = false) =>
    req<TableLineageResult>(
      `/projects/${pid}/lineage/table?name=${encodeURIComponent(name)}${refresh ? "&refresh=true" : ""}`
    ),
  fieldLineage: (pid: string, ref: string) =>
    req<FieldLineageResult>(`/projects/${pid}/lineage/field?ref=${encodeURIComponent(ref)}`),
  fieldLineageRecursive: (pid: string, ref: string) =>
    req<RecursiveLineageRow[]>(
      `/projects/${pid}/lineage/field/recursive?ref=${encodeURIComponent(ref)}`
    ),

  // ── chat ──
  listConversations: (pid: string) => req<Conversation[]>(`/projects/${pid}/conversations`),
  renameConversation: (pid: string, cid: string, title: string) =>
    req<Conversation>(`/projects/${pid}/conversations/${cid}`, {
      method: "PATCH",
      body: JSON.stringify({ title }),
    }),
  deleteConversation: (pid: string, cid: string) =>
    req<void>(`/projects/${pid}/conversations/${cid}`, { method: "DELETE" }),
  createConversation: (pid: string, title = "新对话") =>
    req<Conversation>(`/projects/${pid}/conversations`, {
      method: "POST",
      body: JSON.stringify({ title }),
    }),
  listMessages: (pid: string, cid: string) =>
    req<Message[]>(`/projects/${pid}/conversations/${cid}/messages`),

  // ── 用户画像(自进化③);uid 缺省=当前登录人 ──
  getProfile: (pid: string) => req<UserProfile | null>(`/projects/${pid}/profile`),
  refineProfile: (pid: string) =>
    req<ProfileRefineResult>(`/projects/${pid}/profile/refine`, { method: "POST" }),
  patchProfile: (pid: string, patch: Partial<Pick<UserProfile, "enabled" | "locked_fields" | "role" | "domains" | "terms" | "style">>) =>
    req<UserProfile>(`/projects/${pid}/profile`, { method: "PATCH", body: JSON.stringify(patch) }),

  // ── BI 分析 agent。mode: chain=固定链路 | agent=ReAct 循环;execute=是否自动执行 SQL ──
  listAgentSkills: (pid: string) => req<AgentSkillMeta[]>(`/projects/${pid}/agent/skills`),
  agentAsk: (pid: string, question: string, mode: "chain" | "agent" = "chain", execute = false, maxTables?: number, skillId = "auto") =>
    req<SqlSuggestion>(`/projects/${pid}/agent/ask`, {
      method: "POST",
      body: JSON.stringify({ question, mode, execute, max_tables: maxTables ?? null, skill_id: skillId }),
    }),

  // ── 问答评估 ──
  listEvalFolders: (pid: string) => req<EvalFolder[]>(`/projects/${pid}/eval/folders`),
  createEvalFolder: (pid: string, name: string) =>
    req<EvalFolder>(`/projects/${pid}/eval/folders`, { method: "POST", body: JSON.stringify({ name }) }),
  renameEvalFolder: (pid: string, id: string, name: string) =>
    req<EvalFolder>(`/projects/${pid}/eval/folders/${id}`, { method: "PUT", body: JSON.stringify({ name }) }),
  deleteEvalFolder: (pid: string, id: string) =>
    req<void>(`/projects/${pid}/eval/folders/${id}`, { method: "DELETE" }),
  listEvalItems: (pid: string, folderId?: string | null) =>
    req<EvalItem[]>(`/projects/${pid}/eval/items${folderId ? `?folder_id=${folderId}` : ""}`),
  createEvalItem: (pid: string, body: { question: string; target?: "chat" | "agent_chain" | "agent_loop"; agent_execute?: boolean; reference_answer?: string | null; expected_slugs?: string[]; recall_goal?: string | null; criteria?: EvalCriteria; folder_id?: string | null; tags?: string[]; enabled?: boolean }) =>
    req<EvalItem>(`/projects/${pid}/eval/items`, { method: "POST", body: JSON.stringify(body) }),
  updateEvalItem: (pid: string, id: string, body: Partial<{ question: string; target: "chat" | "agent_chain" | "agent_loop"; agent_execute: boolean; reference_answer: string | null; expected_slugs: string[]; recall_goal: string | null; criteria: EvalCriteria; folder_id: string; tags: string[]; enabled: boolean }>) =>
    req<EvalItem>(`/projects/${pid}/eval/items/${id}`, { method: "PUT", body: JSON.stringify(body) }),
  deleteEvalItem: (pid: string, id: string) =>
    req<void>(`/projects/${pid}/eval/items/${id}`, { method: "DELETE" }),
  importEvalFromChat: (pid: string, limit = 20, folderId?: string | null, target: "chat" | "agent_chain" | "agent_loop" = "chat", agentExecute = false) =>
    req<EvalItem[]>(`/projects/${pid}/eval/items/import-from-chat`, { method: "POST", body: JSON.stringify({ limit, folder_id: folderId ?? null, target, agent_execute: agentExecute }) }),
  triggerEvalRun: (pid: string, note = "", folderId?: string | null) =>
    req<EvalRun>(`/projects/${pid}/eval/runs`, { method: "POST", body: JSON.stringify({ note, folder_id: folderId ?? null }) }),
  listEvalRuns: (pid: string) => req<EvalRun[]>(`/projects/${pid}/eval/runs`),
  getEvalRun: (pid: string, id: string) => req<EvalRunDetail>(`/projects/${pid}/eval/runs/${id}`),

  // SSE 流式问答:逐事件回调
  chatStream: async (
    pid: string,
    cid: string,
    query: string,
    onEvent: (ev: ChatEvent) => void
  ) => {
    const res = await fetch(`${BASE}/projects/${pid}/conversations/${cid}/chat`, {
      method: "POST",
      headers: { "content-type": "application/json", ...moaHeaders() },
      body: JSON.stringify({ query }),
    })
    if (!res.ok || !res.body) throw new Error(`chat 失败: ${res.status}`)
    const reader = res.body.getReader()
    const decoder = new TextDecoder()
    let buf = ""
    for (;;) {
      const { value, done } = await reader.read()
      if (done) break
      buf += decoder.decode(value, { stream: true })
      const parts = buf.split("\n\n")
      buf = parts.pop() ?? ""
      for (const part of parts) {
        const line = part.split("\n").find((l) => l.startsWith("data:"))
        if (line) onEvent(JSON.parse(line.slice(5).trim()))
      }
    }
  },
}
