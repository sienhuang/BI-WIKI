# 动态 Ingest Pipeline — 设计文档

> 状态：设计定稿（未实现）。本文件只描述设计，不含已落地代码。
> 背景：当前 `app/services/ingest/pipeline.py` 的 `ingest_source` 已演化成单体 if/else——
> 每加一种源/处理步骤/prompt 都要改这个 320 行函数。本设计把**取源工具、处理步骤、prompt**
> 三类东西从代码外化为**数据/插件**，让"适配"= 改配置，而非改编排器，并为后续"自进化"提供可写底座。

---

## 1. 目标 / 非目标

**目标**
- 加新源 / 新步骤 / 改 prompt → 注册一个插件或改一条 DB 记录，**不碰编排器**。
- 外化今天写死在 `ingest_source` 里的三类东西：取源工具、处理步骤、prompt。
- 向后兼容：DB 未配置时，行为与今天**完全一致**（默认复刻 table-json / document 两条路）。
- 成为反馈闭环（"自进化"）的底座：系统通过**改配置**变聪明，而非改代码。

**非目标（本期不做）**
- 不做持久化分布式队列（沿用现进程内 `IngestJobRunner` + 并发 10）。
- 不做全 agentic 自主编排（不确定性只关进 `classify` 一个点）。
- 不把 DB 改成唯一真相源等大重构。

---

## 2. 锁定的决策

| # | 决策 | 影响 |
|---|---|---|
| 1 | classify = **规则 + LLM 兜底** | 高置信走规则(免费)；不决时 LLM 选路，按源签名缓存 |
| 2 | recipe = **项目级 DB 可配** | `pipeline_recipe` 表，项目覆盖 > 内置默认 |
| 3 | prompt = **DB 级注册表** | `prompt_template` 表，带版本/active，API 可改 |
| 4 | MVP = **P1 + P2 合并交付** | 框架平移 + prompt/recipe 入库为一个里程碑 |
| 5 | **db-introspect 提级为主源** | 元数据主要来自库表而非文件 → 直连库是一等取源工具 |

---

## 3. 核心抽象

四件东西：**Context（流转载体）+ Step（处理单元）+ Recipe（配置化流程）+ 两个注册表（取源 / prompt）**。

### 3.1 `IngestContext` — 贯穿所有步骤的可变上下文

```python
@dataclass
class IngestContext:
    # 标识
    project: Project
    source: Source
    # 流转数据（步骤逐步填充）
    raw_bytes: bytes | None = None
    text: str | None = None
    route: str | None = None                      # classify 写入：走哪个 recipe
    files: list[ParsedFile] = field(default_factory=list)
    reviews: list[ReviewDraft] = field(default_factory=list)
    written: list[WrittenPage] = field(default_factory=list)
    merged_count: int = 0
    # 服务句柄（依赖注入，步骤从这里取能力）
    svc: Services                                  # repo/store/vectors/embedder/llm/prompts
    # 观测
    metrics: dict[str, float] = field(default_factory=dict)   # llm_chars/enrich_chars/...
    progress: ProgressCb | None = None
```

`Services` 把 repo/store/vectors/embedder/llm_complete/llm_config/prompt_registry 收口，步骤不再各自一长串参数。

### 3.2 `Step` — 单一职责、按名注册

```python
class Step(Protocol):
    name: str
    criticality: Literal["critical", "optional"] = "critical"
    async def run(self, ctx: IngestContext, cfg: dict) -> None: ...   # 读写 ctx，无返回

STEP_REGISTRY: dict[str, Step] = {}
def register_step(step: Step) -> None: STEP_REGISTRY[step.name] = step
```

- `cfg` 是 recipe 里这一步的局部配置（dedup 阈值、用哪个 prompt key、enable flag…）。
- 步骤间只通过 `ctx` 通信（靠 recipe 顺序保证依赖）；将来要强校验可加 `requires/provides`。

### 3.3 `Recipe` — 配置化流程（数据，不是代码）

一个 recipe = 有序 step 列表 + 每步配置。存为 JSON（DB `pipeline_recipe.spec`），下面用 YAML 示意：

```yaml
recipes:
  document:
    steps:
      - { use: extract }
      - { use: classify }                       # 可改写 ctx.route → 切到别的 recipe
      - { use: analyze,  prompt: analysis }
      - { use: generate, prompt: generation }
      - { use: parse }
      - { use: dedup,    high: 0.92, mid: 0.82 }
      - { use: persist }
      - { use: edges }
      - { use: index }
      - { use: reviews }

  table-json:
    steps:
      - { use: extract }
      - { use: render_tables }
      - { use: enrich, prompt: table_enrich, enabled_flag: enrich_tables }
      - { use: persist }
      - { use: index }
      - { use: reviews }

  db-introspect:                                # 见 §6
    steps:
      - { use: render_tables }                  # 源已是归一表 JSON，直接渲染
      - { use: enrich, prompt: table_enrich }
      - { use: persist }
      - { use: index }
      - { use: reviews }

  sql-ddl:                                      # 新增源 = 加这一段，不改代码
    steps: [ {use: extract}, {use: parse_ddl}, {use: render_tables}, {use: persist}, {use: index} ]
```

### 3.4 两个注册表

**SourceProvider 注册表（"获取 source 的工具"）**
```python
class SourceProvider(Protocol):
    name: str
    async def list_objects(self, conn) -> list[SourceRef]: ...    # 可列举（扫描类）
    async def fetch(self, ref: SourceRef) -> tuple[bytes, dict]: ...  # 取字节 + 元数据
# upload / scan(已有) / web_search / db_introspect / api ...
```
取源与处理解耦：上传、定时扫描、Web、**直连库读 DDL** 都只是注册一个 provider。

**Prompt 注册表（prompt 即数据，带版本）**
```python
class PromptRegistry(Protocol):
    def render(self, project_id, key: str, vars: dict) -> str: ...   # 解析 active 版本并渲染
```
- 内置默认从代码常量读（= 现在的 `build_*_prompt`），项目级覆盖存 DB（版本/active，API 可改）。
- 变量：`purpose / schema / existing_titles / source_filename / memory_snippets / ...`。
- 这是"不再手改 prompts.py"的关键，也是 A/B 与自进化的抓手。

---

## 4. 数据模型（决策 #2 #3 #5 落地）

```sql
-- prompt 注册表：项目级覆盖 + 全局默认 + 版本
prompt_template(
  id, project_id NULL,            -- NULL = 全局默认
  key,                            -- 'analysis'|'generation'|'table_enrich'|'classify'
  version INT, body TEXT,
  active BOOL,                    -- 每 (project_id,key) 仅一条 active
  notes, created_at, created_by);
UNIQUE(project_id, key, version);

-- recipe：项目级覆盖 + 内置默认镜像
pipeline_recipe(
  id, project_id NULL,
  name,                           -- 'document'|'table-json'|'db-introspect'|'sql-ddl'
  spec JSONB,                     -- 有序 steps + 每步 cfg
  active BOOL, version INT, created_at, created_by);

-- 取源连接（db-introspect 等 provider），不存明文密钥
source_connection(
  id, project_id, provider,       -- 'db-introspect'
  config JSONB,                   -- engine/host/port/db/scope globs/options
  secret_ref TEXT,                -- 指向 env/secret-manager 的键，非明文
  scan_interval_min INT, created_at);
```

**解析优先级（prompt & recipe 同理）：`项目 active 版本 → 全局默认 → 代码内置常量`。**
代码内置常量永远兜底 → `prompts.py` 不删，降级为"默认种子"；DB 没配时行为 = 今天。

**最小 API（让 #2 #3 真的"可配"）**
```
GET/PUT  /projects/{id}/prompts/{key}                       # 改 prompt，落新 version 并置 active
POST     /projects/{id}/prompts/{key}/activate/{version}    # A/B 切版本
GET/PUT  /projects/{id}/recipes/{name}                      # 改 recipe spec
```

---

## 5. classify（决策 #1 落地）

```python
async def classify(ctx, cfg):
    r = rule_classify(ctx.text, ctx.source.filename, provider_hint=ctx.source.origin)
    if r.confidence >= cfg.get("rule_threshold", 0.8):
        ctx.route = r.route; return
    # 规则不决 → LLM 兜底，按源签名缓存
    key = sig(ctx.text[:4000], ctx.source.filename)
    ctx.route = await cache.get_or_set(
        key,
        lambda: llm_classify(ctx.svc, sample=ctx.text[:4000],
                             choices=recipe_names(ctx.project)))
```
- 规则：扩展名 + 内容嗅探（`looks_like_table_json`、DDL 正则、JSON-schema 探测）+ **provider 提示**
  （db-introspect 来的源直接判 table-json，根本不用 LLM）。
- LLM 兜底的分类 prompt 本身就是 `prompt_template(key='classify')` → 也 DB 可调。
- 输出约束在已知 recipe 名集合内；按源签名缓存避免重复烧。

---

## 6. db-introspect —— 主源（决策 #5）

**关键洞察：它不是新管线，而是新"取源工具"，复用现有确定性表渲染路径。**

库表元数据天然结构化，introspect 产出的**就是今天 `render_table_pages` 已经在吃的那种"表元数据 JSON"**：

```
db-introspect provider
  └─ 连库读 information_schema / 引擎系统表 / SHOW CREATE TABLE
     → 归一成 表元数据 JSON（表名/字段/类型/注释/分区/存储/owner/...）
       → 写对象存储(快照) + 建 Source(scan_key='db.table')      ← 复用 scheduled_import.scan_project
         → 按 db-introspect recipe 调 ingest:
            render_tables → enrich(可选, prompt DB可调) → persist → index → reviews
            （零幻觉、无截断、每表一页，不走 analyze/generate）
```

落点与现有 `scan_project`（`app/services/scheduled_import.py`）同构：把"列 S3 对象"换成"列库里的表"，
其余 下载→hash→存→建 Source→schedule 一模一样。**直接复用**：
- 增量去重：`get_source_by_scan_key` + DDL/注释 hash（未变跳过，不重渲染）。
- 定时扫描：`ScheduledImporter` 周期 introspect。
- 并发：`IngestJobRunner` 的 10 上限。

**引擎无关 + 驱动可插拔（核心设计）**

不锁定引擎。可能是 MySQL / Postgres / Doris / Kyuubi(HiveServer2 网关) / … 形态各异，所以把
"怎么连、怎么读"封进一个**可插拔的 `MetadataDriver`**，provider 只做通用编排，引擎差异全在驱动里。

```python
# 归一契约：驱动无论来自哪种引擎，都尽力填充这同一个结构（缺的留空）
@dataclass
class NormalizedTableMeta:
    db: str; table: str
    comment: str | None
    columns: list[Column]              # name/type/comment/nullable/is_pk/...
    partition_keys: list[str] = []     # 数仓引擎才有；OLTP 库通常空
    storage_format: str | None = None
    location: str | None = None
    owner: str | None = None
    properties: dict = {}              # 引擎私有属性兜底
    ddl: str | None = None             # SHOW CREATE TABLE 原文（可选）

class MetadataDriver(Protocol):
    dialect: str                       # 'mysql'|'postgres'|'doris'|'kyuubi'|...
    async def list_tables(self, scope) -> list[TableRef]: ...
    async def fetch_table(self, ref) -> NormalizedTableMeta: ...

class DbIntrospectProvider(SourceProvider):
    name = "db-introspect"
    def __init__(self, driver: MetadataDriver): self.driver = driver   # 由 source_connection.config 选驱动
    async def list_objects(self, conn): return await self.driver.list_tables(conn.scope)
    async def fetch(self, ref):
        meta = await self.driver.fetch_table(ref)
        return to_table_json(meta), {"scan_key": f"{meta.db}.{meta.table}"}   # 归一 JSON 喂 render_tables
```

**关键：`NormalizedTableMeta` 是把驱动和其余管线解耦的契约**——只定义一次，各驱动尽力填，
`render_tables` 永远只吃归一 JSON，不感知引擎。

**驱动实现分两层，按需增量**
- **Tier A — 通用 SQL 驱动**：凡能走 `information_schema` / 标准 JDBC 的都共用一个驱动。
  一举覆盖 MySQL、Postgres、**Doris(MySQL 协议兼容)**、**Kyuubi(HiveServer2/JDBC)**。早期只做这一个。
- **Tier B — 引擎特定富化**：当 `information_schema` 拿不到分区键/存储格式/owner 时，
  补一个引擎专用读法（如 Hive 系 `DESCRIBE FORMATTED` / `SHOW CREATE TABLE`）。**只在确实需要时才加**。

**安全 / 运维**
- 密钥走 `secret_ref` → env/secret-manager；DB 只存引用，不存明文。
- 只读连接、超时、表数量上限。
- `Source.filename = 'db.table'`，`object_key` 指向快照 JSON，`scan_key = 'db.table'`，复用 `ingested_at` 等全套机制。

### 6.1 血缘 —— 读现成血缘源（已定，不自己推导）

血缘**不靠解析 SQL 推导**，而是**读已提供的现成血缘源**（一张血缘表 / 一份导出 feed / 一个血缘系统接口）。
形态同 §6：再做一个驱动读出归一记录即可，不感知来源细节。

```python
# 归一血缘记录契约（驱动尽力填，缺的留空）
@dataclass
class LineageEdge:
    from_table: str
    to_table: str
    via_job: str | None = None        # 经过的 ETL/调度任务（可选）
    from_column: str | None = None    # 字段级血缘（可选；为空即表级）
    to_column: str | None = None
    kind: str = "table"               # 'table' | 'column'

class LineageDriver(Protocol):
    async def list_edges(self, scope) -> list[LineageEdge]: ...   # 读提供的血缘源
```

**物化为 typed 边**：新增一个 `lineage` step，把 `LineageEdge` 写成图谱里**带类型的有向边**
（`table → (via_job) → table`、`column → column`），而不是今天那种从正文正则抽的弱 wikilink。
这正好填补 `app/services/review_apply.py:66` 标注的"wikilinks 太简单"缺口，也让影响分析/溯源可用。

- 落点：作为独立 SourceProvider（`lineage`）+ `lineage` step；或并入 db-introspect 的一次扫描产物。
- 增量：按 `(from,to,via,kind)` 去重；血缘源更新即重读覆盖。
- 与表/指标页的关系：表页/指标页的"血缘"小节由这些 typed 边渲染得到，单一真相来自边、不重复维护。

---

## 7. 编排器 & 现有逻辑映射

`ingest_source` 瘦成驱动器：

```python
async def ingest_source(seed) -> IngestResult:
    ctx = build_context(seed)
    recipe = pick_recipe(ctx)                       # 项目DB → 默认；初始可由 provider/扩展名给
    for step_cfg in recipe.steps:
        step = STEP_REGISTRY[step_cfg["use"]]
        await emit(ctx, f"· {step.name}")
        await run_step_guarded(step, ctx, step_cfg) # 错误策略见下
        if ctx.route and ctx.route != recipe.name:  # classify 改路 → 切 recipe 续跑
            recipe = resolve_recipe(ctx.project, ctx.route)
    return to_result(ctx)
```

Runner（含已加的 `enrich_tables` 开关）**不动**，并发 10 照旧。

**现有逻辑 → steps（一对一搬家，零行为变化）**

| 今天（`pipeline.py`） | Step | 备注 |
|---|---|---|
| `store.get` + `extract_text` `:157-158` | `extract` | provider 取字节后抽文本 |
| `looks_like_table_json` `:164` | `classify` | 写 `ctx.route`，规则或小模型 |
| `render_table_pages` `:168` | `render_tables` | 确定性、零幻觉 |
| `_enrich_table_pages` `:63-97` | `enrich` | prompt 来自注册表 |
| Step1 分析 `:187` | `analyze` | prompt = 配置 |
| Step2 生成 `:197` | `generate` | prompt = 配置 |
| `parse_*_blocks` `:210` | `parse` | |
| dedup 块 `:239-281` | `dedup` | 阈值 = cfg |
| upsert/`set_page_edges`/`_index_page` `:283-295` | `persist` / `edges` / `index` | 拆三步，可单独复用 |
| reviews 落库 `:298-310` | `reviews` | |

**执行语义**
- **错误策略**：每步声明 `critical | optional`。`extract/persist` critical（失败即 job error）；
  `enrich/index/edges` optional（失败记 metric + progress，继续）——把今天散落的 try/except 框架化。
- **进度**：框架统一 `emit("· {step}")`，步骤内可再细粒度 emit（如 `富化 10/50`）。
- **度量**：步骤往 `ctx.metrics` 累加（`llm_chars/enrich_chars/...`），末尾汇成 `IngestResult` 并计配额。
- **幂等/重跑**：以 source 为单位重跑安全（upsert by slug + 向量覆盖式 + sources 去重），与今天一致。
- **事务边界**：维持现状（逐页 upsert），本设计不引入跨步骤大事务。

---

## 8. 与"自进化"闭环的关系

动态 pipeline 是反馈闭环的**可写底座**。闭环不改代码，只改这些**数据**：

| 反馈信号 | 自动改的"数据" |
|---|---|
| 人改页 / resolve review | 提炼成治理记忆 → 注入 `analyze/generate` 的 prompt 变量 |
| 同类源反复需要某步 | 调整该 recipe 的 step 列表 |
| 误合并 / 漏合并 | 调 `dedup` 的 high/mid 阈值 |
| 某 prompt 版本质量更好 | 切 `prompt active` 版本（A/B 后） |
| 新源类型频繁出现 | classify 学到新路 → 新 recipe |

即：**prompt / step / 阈值 / recipe 全成了可被反馈改写的参数**——这是"越用越聪明"的物理基础。
（详见上层讨论：治理记忆 / Review apply 扩展 / 自动清扫 / 度量黄金集。）

---

## 9. 实施阶段

| 阶段 | 内容 | 交付物 |
|---|---|---|
| **P1+P2（一个里程碑）** | Step/Context/Recipe/registry + `prompt_template`/`pipeline_recipe` 两表 + resolver(项目→默认→代码) + classify(规则+LLM) + 平移现有两条路为 DB 种子 recipe + prompt/recipe 最小 CRUD API | 行为与今天一致(DB 未覆盖时)，测试全绿；prompt/recipe 变成可改数据 |
| **P3（已提级，紧接 P1+P2）** | `db-introspect` provider + `source_connection` + 归一表 JSON + 复用 render/scan/scheduler + 增量 diff | 直连库自动转载元数据，每表一页 |
| **P4** | 反馈回路：人改页/review 裁决 → 治理记忆 → 注入 prompt 变量 | 自进化闭环 |

---

## 10. 待拍板（P3 db-introspect 优先）

1. **引擎不锁定**（已定）：驱动可插拔，形态可能是 MySQL / Postgres / Doris / Kyuubi(HiveServer2 网关) 等。
   策略 = 先做 **Tier A 通用 SQL/JDBC 驱动**（一举覆盖上述大部分），引擎特定富化(Tier B)按需再加。
   归一契约 `NormalizedTableMeta`（§6）先定死，驱动尽力填。
2. **血缘来源**（已定）：**读现成的（提供给你的）血缘源** —— 一张血缘表/导出 feed/血缘系统接口，
   不自己解析 SQL 推导。归一契约 `LineageEdge`（§6.1），物化为图谱 typed 边。待你提供该血缘源的**具体形态/字段**(表名?接口?列含义?)即可精确化驱动。
3. **凭据存放**：env 变量即可，还是接公司 secret-manager / 配置中心。

## 10.5 Step 热重载(运行时改 step 代码免整体重启)

**诉求**:发现某个 step 不满足需求要改代码时,能快速生效,又**不整体重启服务**——否则在途请求会被打断。

**为什么安全**:编排器 `pipeline.py` 每跑一步都重新 `get_step(name)` 从全局 `STEP_REGISTRY` 现查。
重载一个 step 模块 = 重跑它的 `@step(...)` 装饰器 → 用包着**新函数**的新 `_FnStep` 覆盖注册表条目。
- 正在执行的那一步:引用旧 `_FnStep`,Python 引用计数保证旧函数跑完不被回收 → 用旧代码 drain。
- 下一步 / 新 job:再 `get_step` 读到新条目 → 走新代码。
- `register_step` 是一句 dict 赋值(GIL 下原子),无半成品可读。

**落地**(`app/services/ingest/hot_reload.py`):
- `reload_step_module(name)`:`compile()` 预检语法 → `importlib.reload` → 报告 added/changed。
  语法错误**拒绝重载并保留旧版**,不污染线上注册表。
- 只允许重载 step 实现模块;**禁止 `base`(重载会新建 STEP_REGISTRY 打散全局)、`helpers`
  (被各 step 直接 import,重载令其引用陈旧)、`__init__`**。
- `StepFileWatcher`:零依赖 asyncio 轮询 `steps/*.py` 的 mtime,保存即重载(不引入 watchdog)。

**触发方式 / 安全**:
- 管理员 HTTP 接口(`app/api/routes/admin.py`,挂 `/api/v1/admin`):
  `GET /admin/steps`(列已注册 step + 可重载模块)、`POST /admin/steps/reload {"module":"document"|"all"}`。
- 文件保存自动重载:`HOT_RELOAD_WATCH=true` 开启,lifespan 里随 app 启停。
- **鉴权**:`require_admin` 依赖 + `ADMIN_UIDS` 白名单(空 = 禁止所有人);每次重载记审计日志
  (谁/重载了什么/结果)。能在运行进程里执行新代码 = 任意代码执行面,故严格收口。
- **TODO(多 worker 部署,方案待定)**:HTTP reload 只作用于命中的那个 worker;文件监视器则每 worker 各自轮询、天然覆盖全部。
  契合现有「单 worker + 进程内并发(`IngestJobRunner` 上限 10)」模型。统一方案(逐个触发 / 广播重载 / 共享版本号 / 强制文件监视)暂未定;
  对应 `app/api/routes/admin.py` reload_steps 与 `frontend/src/pages/Pipeline.tsx` 的同名 TODO。

配置项见 `.env.example`:`ADMIN_UIDS` / `HOT_RELOAD_ENABLED` / `HOT_RELOAD_WATCH` / `HOT_RELOAD_WATCH_INTERVAL_S`。

## 11. 备注

- P1+P2 需**新建两张表**（`prompt_template`、`pipeline_recipe`）+ P3 再加 `source_connection`；
  DB 迁移待设计签字后统一做。
- 内置默认常量是兜底层：迁移期/回滚期，清空 DB 覆盖即回到今天的行为。

P3 落地完成。151 passed,唯一 1 failed 仍是那个无关的既有 test_auto_weight。

P3 db-introspect 做了什么

核心洞察兑现:introspect 不是新管线,是新取源工具 —— 产出的就是 render_table_pages 已经在吃的表 JSON,复用现有 table-json ingest 全套。

归一契约 metadata.py(引擎无关):
- Column / NormalizedTableMeta(db/table/comment/columns/partition_keys/owner/location/ddl…,驱动尽力填)
- MetadataDriver 协议(dialect / list_tables(scope) / fetch_table(ref))
- to_table_json(meta) —— 把归一结构转成渲染器认识的字段(databaseName/tableName/columns/metadata…)

编排 introspect.py(与 scan_project 同构):
- introspect_to_sources:列表→逐表 fetch_table→归一 JSON 快照→按内容 hash 增量去重(未变跳过)→落主存储→建 Source(scan_key='db.table')
- run_introspect:上面 + 受 IngestJobRunner 并发上限约束地排队 ingest
- GenericSqlDriver(Tier A):用 SQLAlchemy inspect 反射(跑在 to_thread),覆盖 MySQL/Postgres/Doris/Kyuubi 等;引擎特定富化留给 Tier B
- build_dsn:从连接 config + 密钥拼 DSN

source_connection 存储:ORM + 领域模型 + repo CRUD + 协议。不存明文密钥,只存 secret_ref 指向 env。

API(挂在 /projects/{id} 下):
GET/POST/DELETE /connections                  # 管理取源连接
POST  /connections/{cid}/introspect           # 触发:连库→快照→建 Source→排队 ingest
触发时从 os.environ[secret_ref] 取密码建 GenericSqlDriver,跑 run_introspect,返回新建/变更的表清单。

测试(新增 5 个)

归一→合法表 JSON;编排建 Source + 增量去重(再跑全跳过);端到端:introspect 的 Source 走完 ingest 出确定性表页(全列无损、frontmatter 结构化);build_dsn 两种形态;连接 CRUD API(且响应不含明文密钥)。

说明:GenericSqlDriver 真连库的部分依赖环境装了同步驱动(psycopg2/pymysql),无法离线单测,所以用 FakeDriver 验证了全部编排逻辑;真连库属集成验证。

可走的流程

# 建连接(密码放 env PG_PWD)
curl -X POST /api/v1/projects/$PID/connections \
  -d '{"config":{"engine":"postgresql+psycopg2","host":"h","port":5432,"db":"mydb","user":"u","scope":{"schemas":["public"]}},"secret_ref":"PG_PWD"}'
# 触发 introspect → 每张表一个 Source 并自动 ingest 成表页
curl -X POST /api/v1/projects/$PID/connections/$CID/introspect

还差(可选下一步)

- 前端:在 Pipeline 配置页加「取源连接」标签(建连接 + 触发 introspect 按钮),让这条流程也图形化 —— 跟你之前要页面的诉求一致。
- db-introspect 专属 recipe(跳过 extract/classify 直接 render,文档 §6 的优化)。
- Tier B 引擎富化(分区键/存储格式/owner)+ §6.1 血缘驱动。

要我接着把取源连接的前端页面做了吗?这样 P3 也能在界面上点。
