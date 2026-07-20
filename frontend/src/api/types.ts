export interface Project {
  id: string
  name: string
  schema_md: string
  purpose_md: string
  owner_uid?: string | null
  auto_ingest?: boolean | null
  glossary_mining?: boolean | null
  scan_prefix?: string | null
  scan_interval_min?: number
  created_at: string
}

export interface Page {
  id: string
  project_id: string
  slug: string
  type: string
  title: string
  body: string
  frontmatter: Record<string, any>
  content_hash: string
  version: number
  created_at: string
  updated_at: string
}

export interface Usage {
  projects: number
  pages: number
  storage_bytes: number
  llm_chars: number
  limits: {
    max_projects: number
    max_pages: number
    max_storage_bytes: number
    max_llm_chars: number
  }
}

export interface PageRevision {
  id: string
  page_id: string
  version: number
  title: string
  body: string
  frontmatter: Record<string, any>
  editor: string | null
  reason: string
  created_at: string
}

export interface Source {
  id: string
  project_id: string
  filename: string
  object_key: string
  hash: string
  ingested_at: string | null
}

export interface WrittenPage {
  slug: string
  type: string
  title: string
}

export interface IngestResult {
  source_id: string
  source_filename: string
  written_slugs: string[]
  written_pages: WrittenPage[]
  page_count: number
  review_count: number
  merged_count: number   // 自动去重合并掉的页数(M10-2)
  analysis_chars: number
}

export interface Job {
  id: string
  project_id: string
  type: string
  status: "pending" | "running" | "done" | "error"
  payload: Record<string, any>
  detail: string
  result: IngestResult | null
  error: string | null
  created_at: string
  updated_at: string
}

export interface ReviewItem {
  id: string
  project_id: string
  type: string
  title: string
  description: string
  options: string[]
  search_queries: string[]
  pages: string[]
  source_id: string | null
  status: "open" | "resolved"
  resolved_action: string | null
  created_at: string
  updated_at: string
}

export interface SearchHit {
  slug: string
  title: string
  type: string
  score: number
}

export interface GraphNode {
  slug: string
  title: string
  type: string
  link_count: number
}
export interface GraphEdge {
  source: string
  target: string
}
export interface GraphData {
  nodes: GraphNode[]
  edges: GraphEdge[]
}
export interface RelatedPage {
  slug: string
  title: string
  type: string
  score: number
  signals: Record<string, number>
}

export interface LineageEdge {
  name: string
  field_edges: number
}
export interface TableLineageResult {
  table: string
  enabled: boolean
  upstream: LineageEdge[]
  downstream: LineageEdge[]
}
export interface FieldLineageResult {
  enabled: boolean
  target: Record<string, unknown> | null
  sql: string | null
  lineage: Record<string, unknown>[]
  error?: string | null
}
export interface RecursiveLineageRow {
  depth: number
  target_field_name: string
  target_dataset_name: string
  source_field_name: string
  source_dataset_name: string
  lineage_type: string
  [k: string]: unknown
}

export interface Conversation {
  id: string
  project_id: string
  owner_uid?: string | null
  title: string
  created_at: string
  updated_at: string
}
export interface Message {
  id: string
  conversation_id: string
  role: string
  content: string
  references: { slug: string; title: string; type: string; score: number }[]
  created_at: string
}

export type ChatEvent =
  | { type: "references"; items: Message["references"] }
  | { type: "token"; text: string }
  | { type: "done"; message_id: string }
  | { type: "error"; message: string }

export interface EvalFolder {
  id: string
  project_id: string
  name: string
  created_at: string
  item_count: number
}

export type EvalTarget = "chat" | "agent_chain" | "agent_loop"

export interface EvalCriteria {
  required_sql_terms?: string[]
  forbidden_sql_terms?: string[]
  expected_result?: Record<string, string | number | boolean | null>
  answer_min_score?: number
  expected_actions?: string[]
  require_correction?: boolean
  skill_id?: string
  expected_skill?: string | null
}

export interface EvalItem {
  id: string
  project_id: string
  folder_id: string | null
  folder_name: string
  question: string
  target: EvalTarget
  agent_execute: boolean
  reference_answer: string | null
  expected_slugs: string[]
  recall_goal: string | null
  criteria: EvalCriteria
  tags: string[]
  enabled: boolean
  created_at: string
  updated_at: string
}

export interface FolderScore {
  avg: number
  count: number
  recall?: number
  recall_count?: number
}

export interface EvalRun {
  id: string
  project_id: string
  folder_id: string | null
  status: "pending" | "running" | "done" | "error"
  trigger: "manual" | "scheduled"
  model: string | null
  note: string
  item_count: number
  done_count: number
  avg_score: number | null
  recall_rate: number | null
  folder_scores: Record<string, FolderScore>
  capability_scores: Record<string, {
    count: number
    pass_rate: number
    check_rates: Record<string, number>
  }>
  error: string | null
  created_at: string
  finished_at: string | null
}

export interface EvalResult {
  id: string
  run_id: string
  item_id: string | null
  question: string
  target: EvalTarget
  folder: string
  reference_answer: string | null
  answer: string
  score: number | null
  recall_hit: boolean | null
  reason: string
  refs: { slug: string; title: string; type: string; score: number }[]
  details: {
    rewritten_query?: string
    tables?: { slug: string; title: string; score: number; has_semantics: boolean }[]
    sql?: string
    explanation?: string
    skill?: AgentSkillRoute
    steps?: { step: number; thought?: string; action: string; action_input?: Record<string, unknown>; observation?: string; raw?: string }[]
    validation?: { ok?: boolean; notes?: string[] }
    execution?: Partial<ExecutionResult> & { preview_truncated?: boolean }
  }
  metrics: {
    kind?: EvalTarget
    checks?: Record<string, boolean>
    passed?: boolean
    score?: number | null
    failed?: string[]
    answer_score?: number | null
    answer_reason?: string
    recall_hit?: boolean
  }
  created_at: string
}

export interface EvalRunDetail {
  run: EvalRun
  results: EvalResult[]
}

// ── 动态 pipeline 配置 ──
export interface PromptResolved {
  key: string
  body: string
  version: number
  active: boolean
  source: "project" | "code-default"
}

export interface RecipeStep {
  use: string
  [k: string]: unknown
}

export interface RecipeResolved {
  name: string
  spec: { steps: RecipeStep[] }
  version: number
  source: "project" | "code-default"
}

export interface SourceConnection {
  id: string
  project_id: string
  provider: string
  config: Record<string, unknown>
  secret_ref: string | null
  scan_interval_min: number
  created_at: string
}

export interface IntrospectResult {
  created: string[]
  count: number
}

export interface StepsInfo {
  registered: string[]
  reloadable_modules: string[]
  module_steps: Record<string, string[]>
  hot_reload_enabled: boolean
  watch_enabled: boolean
}

export interface ReloadResult {
  module?: string
  added?: string[]
  changed?: string[]
  now_registered?: string[]
  created_file?: boolean
  reloaded?: ReloadResult[]
}

// glossary 词条补库映射(enrich)
export interface GlossaryEnrichProposal {
  slug: string
  title: string
  aliases: string[]
  exact: string[]      // 精确匹配的代号(高置信)
  prefix: string[]     // 前缀匹配的代号(低置信,需确认)
  expansions: string[] // 拟写入/已写入的库前缀
  applied: boolean
}

export interface GlossaryEnrichResult {
  applied: boolean
  code_inventory: Record<string, number>
  proposals: GlossaryEnrichProposal[]
}

// 自进化③:用户画像
export interface ProfileTerm {
  term: string
  meaning?: string
}
export interface UserProfile {
  id: string
  project_id: string
  owner_uid: string
  role: string
  domains: string[]
  terms: ProfileTerm[]
  style: string
  tentative: { domains?: string[]; terms?: ProfileTerm[] }
  enabled: boolean
  locked_fields: string[]
  version: number
  source_cursor: string
  updated_at: string
  updated_by: string
}
export interface ProfileRefineResult {
  updated: boolean
  profile: UserProfile | null
}

// BI 分析 agent(M0:SQL 建议,不执行)
export interface SqlValidation {
  ok: boolean
  read_only: boolean
  has_limit: boolean
  unknown_tables: string[]
  notes: string[]
}
export interface GroundedTableMeta {
  slug: string
  title: string
  score: number
  has_semantics: boolean
}
// agent(ReAct)模式下,每一轮的思考/动作/观察摘要
export interface AgentStep {
  step: number
  thought?: string
  action: string                       // 工具名,或 "(parse_error)"
  action_input?: Record<string, unknown>
  observation?: string
  raw?: string                         // parse_error 时保留原始输出片段
}
export interface AgentSkillMeta {
  id: string
  name: string
  version: number
  description: string
  triggers: string[]
  allowed_actions: string[]
  tags: string[]
}
export interface AgentSkillRoute extends Partial<AgentSkillMeta> {
  matched?: boolean
  selection?: string
  reason?: "auto_matched" | "explicit" | "disabled" | "no_match"
}
// M1 只读执行结果(未执行时 execution 为空对象、answer 为空串)
export interface ExecutionResult {
  ok: boolean
  columns: string[]
  rows: unknown[][]
  row_count: number
  truncated: boolean
  engine: string
  query_id: string                     // OneSQL queryId，用于审计/续接/取消
  executed_sql: string
  elapsed_s: number
  error: string                        // 非空即失败(未开启/被拒/报错/超时)
}
export interface SqlSuggestion {
  question: string
  rewritten_query: string
  tables: GroundedTableMeta[]
  sql: string
  explanation: string
  validation: SqlValidation
  grounded: boolean
  mode: string                         // chain=固定链路 | agent=ReAct 循环
  steps: AgentStep[]                   // agent 模式:每步摘要;chain 模式为空
  execution?: ExecutionResult          // M1:执行结果;未执行为 {} / undefined
  answer?: string                      // M1:基于真实数字的回答;未执行为空
  skill?: AgentSkillRoute              // Loop Skill 路由结果；含命中/禁用/未命中状态
}
