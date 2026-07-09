# BI-WIKI 自进化设计（Self-Evolution）— 设计文档

> 状态：设计稿（未实现）。借鉴 Nous Research 的 hermes-agent 自进化思路，为 BI-WIKI 找到几个「越用越聪明」的落地点。
> 三个目标：**① 回答越来越准 ② 越来越懂人/团队 ③ 知识库内容越来越好**。
> 本文档随实施推进持续更新，末尾「进度日志」记录每一步的操作与修改。

---

## 0. 核心判断：闭环只差最后一步

BI-WIKI 自进化的**原料已经全部具备**，但两个循环目前都是**开环**的——跑完就停在报告 / 等人：

- `eval`：答题 → LLM 裁判打分(0-100) + recall 判定 → 全量落库 → **就停了**。分数低了没有任何后续动作，分数无人消费。
- `refine`：治理扫描 / 语义聚类 → LLM 产出知识页 + review → **停在等人审批**。而且是**盲扫**(扫全部)，不知道该往哪使劲。
- 真实问答：问题 + 答案 + 检索到的页(带 score)**全都落库**(`Message.references`)，但**没人回头去学**。

hermes 自进化的全部精髓 = **闭环 + 后台自动 + 护栏**：每 N 轮自动 fork 一个受限评审去沉淀经验，不阻塞主流程，还有「不该学什么」的护栏。

**结论**：BI-WIKI 缺的不是能力，是把这些开环接起来的那根线。而且 BI-WIKI 比 hermes 还多一样东西——`review` 人工审批工作流，这天然就是最好的护栏。

---

## 1. 概念映射（hermes → BI-WIKI）

| hermes 的机制 | BI-WIKI 里对应什么 | 现成挂载点 |
|---|---|---|
| MEMORY（你是谁 / 现状） | **用户 / 团队画像** | `app/services/chat.py:36` `_system_prompt()` 注入 |
| SKILL（这类活怎么干） | **glossary + 查询改写配方 + 检索参数 + prompt** | rewrite 已读 `type=glossary` 页 |
| 后台评审 nudge（自动触发，每 N 轮） | **一个「学习调度器」** | 已有 3 个 scheduler(import/eval/refine)，加第 4 个 |
| curator 生命周期（用得多留，没用归档） | **按被检索/引用频次给 KB 内容加权/降权** | `Page.weight` 已存在 |
| 「从经验里长 skill」 | **从真实问答自动长评测集 + 长 glossary** | 问答已全量落库 |
| 「不要固化临时性失败」的护栏 | **review 审批工作流** | `app/api/routes/reviews.py` 已有 |

> 结构性差异（要清醒）：hermes 进化的是一个 **agent**（记忆/技能改变行为）；BI-WIKI 是 **RAG 服务**——它的「记忆」= KB 内容 + 用户画像，它的「技能」= 检索配方 / prompt / glossary。映射按上表理解，不要生搬。

---

## 2. 现状关键事实（实现细节，供接线用）

### 2.1 答题链路（`app/services/chat.py` / `app/api/routes/chat.py`）
- **有状态会话**：Conversation(带 `owner_uid` 做用户隔离) + Message(role/content/references)，问答全量落库。
- `chat_stream()` 流程：存用户消息 → 查询改写(可选) → 混合检索 → 组 context → 注入 system prompt + 近 10 条历史 → 流式 LLM → 存 assistant 消息(含 refs 带 score)。
- **系统提示**(`prompt_registry.py`)：「仅依据知识库内容回答；不足就直说不知道，不要编造」。可按项目在 DB 覆盖。**今天无任何按用户/团队的个性化。**
- **个性化注入点**：`_system_prompt(repo, project_id, context)` 是最干净的钩子——加一个 `user_profile` 参数即可。

### 2.2 检索（`app/services/search/hybrid.py`）
- **混合检索**：关键词 + 向量，各自 min-max 归一化后凸组合；页 weight 在融合后乘上；精确匹配加权(标题全等 +10 / 标题含 +5 / 正文含 +2)。
- **旋钮**：`kw_weight` / `vec_weight` / `min_weight` / top-k / `Page.weight`。
- **查询改写**(`search/rewrite.py`)：可选，**已消费 `type=glossary` 页**作为业务词表，把中文名/业务名展开成库表英文名/前缀。失败静默回退原查询。

### 2.3 eval（`app/services/eval/`）
- 每题：`answer_once()`(走线上同款检索+LLM) → LLM 裁判打分 → recall 判定(glob `expected_slugs` 或 LLM 判 `recall_goal`)。
- 产出：`EvalResult`(逐题) + `EvalRun`(avg_score / recall_rate / folder_scores)。
- 触发：手动 API + `ScheduledEvaluator`(定时)。
- **停在哪**：只 log + 落库，**不触发任何 KB 动作**，分数无人消费。← 待闭合

### 2.4 refine（`app/services/refine/`）
- P1 治理扫描(纯规则)：未确认分层 / 跨环境重名 / 缺注释 / 孤儿表 → 产 `finding` 页 + review。
- P2 语义聚类 + LLM 提炼：聚类 → 逐簇 LLM 抽 concept/finding/methodology/synthesis(向量去重 ≥0.92 跳过) → **backfeed** 回写要点进 entity 页。
- P3 表语义建模(NL2SQL)：逐表产 `semantic_model`(grain/metrics/aliases) 写回。
- **停在哪**：产出知识页 + review，**不自动采纳**；且**盲扫**，无信号导向。← 待靶向 + 待闭合

### 2.5 review（`reviews.py` / `review_apply.py`）
- 人工审批：`resolve` 时若 action ∈ 建页动作 → `apply_create_page()` 自动建页+建边+索引。**这就是现成的护栏。**

---

## 3. 六个自进化点

### 🎯 目标一：回答越来越准

**① eval → refine 闭环（最高杠杆）**
- hermes 模式：后台评审「要 ACTIVE，不能只报告不行动」。
- 信号：`recall_rate` 低 + `expected_slugs` 未命中 → 缺页/页不够好；某 `folder_scores` 类别持续低分 → 该类知识薄弱。
- 动作：新调度器读 eval 结果，对薄弱点**靶向**触发 refine——缺页→起「建页」review；页存在但答不好→enrich 那几页。
- 护栏：高置信自动建，拿不准丢进 review 队列。

**② 从真实问答自动长评测集**
- hermes 模式：从经验沉淀，越用测试面越广。
- 信号：线上得到好答案的问答(问题 + 那次检索到的 slugs)。
- 动作：后台采样，把「答得好」的提炼成回归评测项(检索 slugs 当 `expected_slugs`)；评测集自动增长 → 防回归。
- 护栏：只收高分且有引用；去重。

### 🎯 目标二：越来越懂人/团队（Honcho / memory 的活）

**③ 用户 / 团队画像（当前空白，greenfield 最大）**
- hermes 模式：memory + Honcho 辩证——后台定期从历史对话提炼「这个人是谁」。
- 信号：某 `owner_uid` 最近的对话历史。
- 动作：后台评审(每 N 轮，cadence 门控)提炼：角色、常问领域、习惯口径/术语、偏好答案风格；存 profile → 注入 `_system_prompt()`。
- 护栏(抄 hermes)：只沉淀**稳定**的角色/领域/术语；「某次问过 X」不能固化成「永远关心 X」。

**④ 团队词表反哺 glossary（闭环最短，先做）**
- hermes 模式：skill = 「为这个用户怎么干这类活」。
- 关键：**查询改写器已经在读 `type=glossary` 页**。
- 动作：后台把团队反复出现的业务词/中文名/简称聚类 → 提炼候选 glossary 条目 → 过 review → 变成 glossary 页 → 改写器立刻更准 → 检索更准 → 答案更准。**零新增基础设施。**

### 🎯 目标三：知识库内容越来越好

**⑤ 用「我不知道」和检索失败驱动 refine 靶向**
- hermes 模式：completeness critic——「还缺什么？」
- 信号：system prompt 让模型「不足就说不知道」——**这些「不知道」是最直接的缺口信号**；加 eval recall 未命中。
- 动作：记录并聚类缺口(「老问 X 但库里没有」) → 自动起「建页」review；让 refine 从**盲扫**变成**哪里薄补哪里**。

**⑥ 给自动生成的知识页加生命周期（curator）**
- hermes 模式：curator——用得多的留，长期没用 active→stale→archived。
- 信号：refine 产出的 concept/finding 页有没有在真实答案里被检索/引用。
- 动作：频繁引用→抬 `weight`；建了 N 天从没被检索→降权/归档。防噪音。
- 挂载点：`Page.weight` 已存在。

---

## 4. 实施顺序（杠杆高 × 风险低 × 复用现成）

1. **④ 团队词表 → glossary**：复用现成改写器 + review，闭环最短，几乎零风险，先做。
2. **① eval → refine 闭环**：接上最可惜的开环，靶向补知识库。
3. **③ 用户画像**：greenfield 收益最大，护栏要小心，单独设计。
4. **② ⑤ ⑥**：增强项，让前三个越跑越准。

**一句话方法论**：`信号 → 后台自动提炼 → 护栏/审批 → 反哺回主链路`。BI-WIKI 的信号(eval 分数、检索失败、「不知道」、真实问答)和主链路(检索、glossary、prompt、KB 内容)都在，用这个套路接起来即可自进化。

---

## 5. 自进化点 ④ 落地方案：团队词表 → glossary（可动手）

> 状态：设计稿（待实现）。这是推荐的第一个落地点——闭环最短、复用现成机制、几乎零风险。

### 5.1 一句话原理

团队在真实问答里反复出现的业务名 / 中文名 / 简称（如「无尽对决 / 决胜巅峰 / ML」），
如果没进 glossary，改写器就展不开成库表标识（`ml_ods*`），检索必然对不上。
**从真实问答里自动挖出这些「未覆盖的高频业务词」→ LLM 提炼成候选词条 → 过 review 审批 → 落成 `type=glossary` 页 → 改写器立刻用上 → 检索更准 → 回答更准。**
对应 hermes 的「从经验里长 skill + 护栏(审批)」。

### 5.2 闭环全景

```
真实问答(Conversation/Message，已全量落库)
   │  ① 采样最近 N 天问答
   ▼
候选词挖掘 miner
   │  ② 抽 user 问题里的业务词/中文名/简称
   │  ③ 过滤:已被 glossary 覆盖的 / 低频的 → 丢弃(护栏)
   │  ④ 缺映射信号加权:该问题检索 refs 空 或 答案含「不知道」→ 更可能缺词条
   ▼
LLM 提炼候选词条 (term → 库名/前缀/英文名/同义词/说明)
   │  ⑤ 每条生成一个 ReviewItem(type=glossary-term, options=[建词条,忽略])
   ▼
review 队列(人工审批 = 护栏)
   │  ⑥ resolve「建词条」→ apply_create_glossary
   ▼
type=glossary 页(建边 + 向量化)
   │  ⑦ 下次改写:_glossary_context 自动读到 → 展开业务名
   ▼
检索更准 → 回答更准（可选:⑧ 回归评测量化提升，接自进化点 ②）
```

### 5.3 缺映射信号（怎么判断「这个词该进词表」）

对最近 N 天的每个会话，遍历 `list_messages`，成对取 (user 问题, 紧随的 assistant 回答)：

- **强信号**（几乎肯定缺词条）：assistant `references` 为空，或答案正文命中「不知道 / 知识库没有 / 未检索到」等模式（与 system prompt 的兜底话术对齐）。
- **弱信号**：refs 的最高 `score` 偏低（阈值可配），说明检索勉强。
- **词频门控**：候选词必须在 **≥ `min_freq` 次问题** 中出现、且来自 **≥ `min_users` 个 `owner_uid`**（团队级而非个人口癖）。低于门限一律丢弃——**这是「不固化临时性/一次性东西」的护栏**。
- **去重**：候选词若已被现有 glossary 页（`list_pages(type=glossary)`）的 title/body 覆盖，跳过。

### 5.4 组件与文件落点

**新增包 `app/services/glossary/`**

- `miner.py`
  ```python
  # 挖掘 + 提炼 + 建 review。不直接建页(建页走 review 护栏)。
  async def mine_glossary_candidates(
      *, repo, llm_complete, llm_config,
      project_id: UUID,
      lookback_days: int,
      min_freq: int,
      min_users: int,
      max_candidates: int,
  ) -> list[GlossaryCandidate]:
      """扫最近问答 → 抽高频未覆盖业务词 → 缺映射信号加权 → LLM 提炼 → 返回候选。"""

  async def propose_and_review(
      *, repo, llm_complete, llm_config, project_id: UUID, cfg,
  ) -> int:
      """mine → 逐条 create_review(type='glossary-term')。返回新建 review 数。"""
  ```
  `GlossaryCandidate`(纯 Pydantic，放本模块或 domain）：
  ```python
  class GlossaryCandidate(BaseModel):
      term: str                 # 业务名/中文名，如「无尽对决」
      aliases: list[str] = []   # 同义/简称：决胜巅峰、ML
      expansions: list[str] = []# 库名/前缀/英文名：ml_ods*、MLBB
      note: str = ""            # 一句话说明
      freq: int = 0             # 命中问题次数
      user_count: int = 0       # 命中用户数
      example_questions: list[str] = []  # 举证(写进 review.description)
  ```

- `scheduler.py` — `ScheduledGlossaryMiner`，**逐行仿 `app/services/refine/scheduler.py`**（进程内定时器，`interval_min<=0` 关闭，`_last` 记上次触发的单调时间，tick 里对每个项目调 `propose_and_review`）。

**修改 `app/services/review_apply.py`** — 新增 glossary 建页路径（不复用 `apply_create_page`，因为词条正文格式特殊）：
```python
async def apply_create_glossary(
    *, repo, embedder, vectors, project_id, review, editor=None,
) -> str:
    """据 glossary-term review 建一个 type=glossary 页,返回 slug。"""
    # review.description 里已带结构化候选(或从 review 附带字段解析)
    # 组装 body 见 §5.5;type 固定 "glossary";upsert_page + set_page_edges + _index_page
```
> 说明：候选的结构化字段（aliases/expansions/note）建议随 review 落库。`ReviewItem` 无自定义字段，可将结构化 JSON 序列化进 `description`，或把 `aliases/expansions` 塞进 `search_queries`（复用现字段），`apply_create_glossary` 再解析。二选一，倾向前者（description 存人类可读文本 + 末尾一个 ```json 块）。

**修改 `app/api/routes/reviews.py`** — 让「建词条」动作路由到新路径：
```python
_CREATE_GLOSSARY_ACTIONS = {"建词条", "Create Glossary"}
# resolve_review 内:
if payload.action in _CREATE_GLOSSARY_ACTIONS:
    created_slug = await apply_create_glossary(...)
elif payload.action in _CREATE_ACTIONS:
    created_slug = await apply_create_page(...)
```

**修改 `app/main.py`（lifespan）** — 仿 `refiner` 段落，构造并（按开关）启动 `ScheduledGlossaryMiner`，`app.state.glossary_miner = ...`，关闭时 `stop()`。

**新增 prompt（`PromptRegistry`，category="search"）** — `glossary_propose` / `glossary_propose_user`：
输入 = 一批候选词 + 举证问题 + 现有 glossary 摘要（防重复/对齐口径）；
输出 = 每个词的结构化词条（term/aliases/expansions/note），要求「只依据举证，拿不准就少写，不要编造库名」。

**手动触发路由（可选，先于定时器做，便于验证）** — 在 `app/api/routes/refine.py` 旁或新 `glossary.py`：
`POST /api/v1/projects/{pid}/glossary/mine` → 调 `propose_and_review` → 返回新建 review 数。

### 5.5 glossary 页格式约定（关键：rewriter 怎么消费）

改写器 `_glossary_context` 用 `## {title}\n{body[:1500]}` 喂给 LLM。所以词条要把「谁 → 展开成什么」写到 **title + body 前部**：

- `slug`：`gloss-<拼音或英文缩写>`（`_slug()` 会清洗）
- `type`：`"glossary"`
- `title`：`无尽对决（MLBB）`
- `body`：
  ```markdown
  别名/中文名：无尽对决、决胜巅峰、ML
  对应库/前缀：ml_ods*、ml_dw*
  英文名：Mobile Legends: Bang Bang（MLBB）
  说明：一句话业务口径。
  ```
- `frontmatter`：`{"origin": "glossary-miner", "tags": ["自进化"], "evidence_qids": [...]}`（`origin` 便于日后 curator 识别自动产出物，接自进化点 ⑥）。

### 5.6 护栏（照抄 hermes 的克制）

1. **人工审批**：miner 只建 review，**从不直接建页**。这是最终护栏（BI-WIKI 已有，直接用）。
2. **词频/多用户门控**：`min_freq` + `min_users`，滤掉一次性、个人口癖。
3. **去重**：已被 glossary 覆盖的不再提。
4. **不编造**：LLM prompt 明确「拿不准的库名宁可留空，让人工补」；`expansions` 允许为空。
5. **可回滚**：词条是普通 page，走 `PageRevision`，建错可删/改。
6. **配置默认关**：定时器 `interval_min` 默认 0，先手动跑观察质量，再开定时。

### 5.7 配置项（`app/config.py`，仿现有 refine/eval 命名）

| 键 | 默认 | 说明 |
|---|---|---|
| `glossary_mining_enabled` | `false` | 总开关 |
| `glossary_mining_interval_min` | `0` | 定时间隔（0=只手动） |
| `glossary_mining_lookback_days` | `7` | 采样最近几天问答 |
| `glossary_mining_min_freq` | `3` | 候选词最少命中问题次数 |
| `glossary_mining_min_users` | `2` | 候选词最少命中用户数 |
| `glossary_mining_max_candidates` | `20` | 每轮最多提多少候选（控 LLM 成本） |

### 5.8 分阶段实施步骤

- **阶段 A（手动闭环，先跑通）**：`miner.py`（mine + propose_and_review）+ `apply_create_glossary` + reviews 路由动作 + 手动触发路由 + prompt。验收：手动 POST mine → review 队列出现候选 → 前端点「建词条」→ glossary 页生成 → `SEARCH_REWRITE_ENABLED=true` 下同问题检索命中改善。
- **阶段 B（自动化）**：`ScheduledGlossaryMiner` + main.py 接线 + 配置项。验收：开定时后周期性产候选，不重复、不刷屏。
- **阶段 C（度量，接自进化点 ②）**：建词条后对相关举证问题重跑检索/评测，量化「建词条前后 recall/score」提升，写进本文档进度日志。

### 5.9 测试要点

- 单测 `miner`：构造带/不带缺映射信号的假问答，验证词频门控、去重、缺映射加权。
- 单测 `apply_create_glossary`：给定候选 → 生成的 page `type=glossary`、body 含展开映射、已建边+向量化。
- 集成：mine → review → resolve(建词条) → `rewrite_query` 能读到新词条并展开。

---

## 6. 进度日志（每一步操作记录在此）

| 日期 | 阶段/点 | 操作 | 状态 | 备注 |
|---|---|---|---|---|
| 2026-07-06 | — | 完成 hermes 自进化机制调研 + BI-WIKI 现状分析，产出本设计文档 | ✅ 完成 | 详见本文档 §0-§4 |
| 2026-07-06 | ④ | 团队词表→glossary 可动手落地方案 | ✅ 方案完成 | 详见 §5；下一步按阶段 A 写代码 |
| 2026-07-07 | — | 深读 hermes-agent 自进化机制 + 核对 BI-WIKI 现状（95% 吻合） | ✅ 完成 | 精化点见下方「阶段 A 落地记录」 |
| 2026-07-07 | ④ | 阶段 A 实现（miner + apply_create_glossary + 路由 + prompt + 单测） | ✅ 完成 | 见「阶段 A 落地记录」；10 个新单测全绿 |
| 2026-07-07 | ④+ | glossary 补库映射 enrich（KB→expansions 回填 + 审阅页按钮） | ✅ 完成 | 见 §7.5；补「词条有别名无库映射」缺口 |
| 2026-07-07 | ④+ | miner 结构化喂入代号清单，自动候选自带 expansions | ✅ 完成 | 见 §7.6；真实 LLM 验证 无尽对决→mlbb |
| 2026-07-07 | ④ | 阶段 B 实现（ScheduledGlossaryMiner 定时器 + main.py 接线 + 配置） | ✅ 完成 | 见 §8；逐行仿 ScheduledRefiner，3 个调度语义单测全绿 |
| 2026-07-08 | ④ | 阶段 C 实现（measure_glossary_impact + /glossary/measure 路由 + 单测） | ✅ 完成 | 见 §9;before(原查询)/after(强制改写)对比 recall+top-score,4 用例全绿 |
| 2026-07-08 | ④ | 阶段 C 手动验证 | ✅ 接口连通 | `POST /api/v1/projects/{pid}/glossary/measure` curl 跑通(补 `/api/v1` 前缀 + 身份头);真实词条 before/after 数值按需逐条填入本表 |
| 2026-07-08 | ① | eval→refine 靶向闭环落地方案 | ✅ 方案完成 | 详见 §10;三类薄弱点(缺页/弱答/弱类)→ 靶向 review;默认 review-only |
| 2026-07-08 | ① | 阶段 A 实现(analyzer + propose_reviews + 手动路由,仅缺页闭环) | ✅ 完成 | 见 §11;复用 apply_create_page 零新增建页代码;5 个新单测全绿 |
| 2026-07-08 | ① | 阶段 B 实现(弱答归类 + apply_enrich_page + reviews 富化动作) | ✅ 完成 | 见 §12;弱答靶向富化检索到的页;9 个新单测全绿(累计) |
| 2026-07-08 | ① | refine 打通:RefineAgent 按 slug 靶向 + 修 i=644 bug + runner/路由穿透 | ✅ 完成 | 见 §13;run_refine/modeling/metric_modeling 加 only_slugs;i=644 调试残留致建模全废已修(该测试转绿) |
| 2026-07-08 | ① | 接 feedback→refine:focus_hint 穿透 + 富化按页类型调度靶向 refine 作业 + 弱类跨轮历史 + 端到端测 | ✅ 完成 | 见 §14;富化 entity/metric→调度带 hint 的靶向 refine 作业(其余类型退化追加段);弱类连续 min_runs 轮低分;e2e 全链路测绿(239 passed) |
| 2026-07-08 | ① | 阶段 C:ScheduledEvalFeedback 定时器 + main 接线 | ✅ 完成 | 见 §16;补上自动触发点(此前 propose_reviews 仅手动 API 可触发);last_run 游标去重;4 个调度单测绿(243 passed) |
| 2026-07-08 | ③ | 用户画像方案设计 | ✅ 方案完成 | 见 §15;存专用表 UserProfile,自动沉淀+用户可见可纠偏;注入 `_system_prompt()` |
| 2026-07-08 | ③ | 阶段 A 实现(影子模式:UserProfile 表 + profiler + 手动路由 + prompt/配置) | ✅ 完成 | 见 §17;只提炼存表**不注入**;跨版本转正硬护栏;14 个新单测全绿 |
| 2026-07-09 | ③ | 阶段 B 初步(画像注入 chat + PATCH 可纠偏) | ✅ 完成 | 见 §18;`profile_inject_enabled` 门控(默认关)、只注 active 不注 tentative、置于 KB 铁律之后;265 passed |
| 2026-07-09 | ③ | 前端「我的画像」页 + uid 缺省=当前登录人 | ✅ 完成 | 见 §18.4;查看/编辑/锁字段/开关/重新提炼;tsc 通过、后端 profile 9 用例全绿 |
| 2026-07-09 | ③ | 阶段 C:ScheduledProfiler 定时器 + main 接线 | ✅ 完成 | 见 §19;逐行仿 ScheduledGlossaryMiner,per-项目节流、per-用户 refine(cadence 门控在内部);默认关;4 个调度单测绿,270 passed |

> 后续每次 session 推进，在此表追加一行，并在需要时展开子章节记录细节决策。

---

## 7. 阶段 A 落地记录（2026-07-07）

进化点 ④ 阶段 A（手动闭环）已实现并通过测试。挖词方式采用**客户端抽词+门控 → LLM 结构化**（门控是护栏，LLM 只做结构化）。

### 7.1 交付清单

| 文件 | 变更 |
|---|---|
| `app/services/glossary/__init__.py` | 新增（包说明） |
| `app/services/glossary/models.py` | 新增 `GlossaryCandidate`（term/aliases/expansions/note + freq/user_count/example_questions 举证） |
| `app/services/glossary/miner.py` | 新增 `_extract_terms`（连续中文串 2–8 字 + ASCII 缩写，**不用 tokenize 的 bigram**）、`_has_miss_signal`（refs 空 / 答案命中「不知道」/ 最高 score < weak_score）、`mine_glossary_candidates`、`propose_and_review` |
| `app/services/review_apply.py` | 新增 `apply_create_glossary` + `_parse_glossary_candidate`（从 description 的 ```json 块还原候选，退化到 title）；建 `type=glossary` 页（body 按 §5.5 格式，改写器靠它消费） |
| `app/api/routes/reviews.py` | 加 `_CREATE_GLOSSARY_ACTIONS={"建词条","Create Glossary"}`，`resolve_review` 优先分流到 `apply_create_glossary` |
| `app/api/routes/glossary.py` | 新增 `POST /projects/{pid}/glossary/mine` → `propose_and_review` → `{"created": n}` |
| `app/services/ingest/prompt_registry.py` | `search` 域加 `glossary_propose`（system，禁臆造库名）/ `glossary_propose_user` |
| `app/config.py` | 加 `glossary_mining_*` 7 项（enabled/interval_min 留给阶段 B） |
| `app/main.py` | 注册 glossary 路由 |
| `tests/test_glossary_miner.py` / `tests/test_glossary_apply.py` | 抽词/信号单测 + 门控（min_freq/min_users/去重/lookback）+ 建页集成，10 个用例全绿 |

### 7.2 从 hermes 学到、但阶段 A 暂缓的精化点（待办）

1. **后台评审路由到廉价模型 + digest 压缩历史**（hermes `background_review.py:_resolve_review_runtime` / `_digest_history`）：glossary miner 的 LLM 提炼步骤应支持 `auxiliary` 模型 + 采样压缩，而不只靠 `max_candidates` 控成本。阶段 A 先用主模型 + `max_candidates`。
2. **curator 用 `.usage.json`(last_activity_at/use_count) 驱动内容生命周期**（hermes `curator.py`）：正是进化点 ⑥（`Page.weight` 生命周期）的现成范式——glossary 页 `frontmatter.origin="glossary-miner"` 已埋点，便于日后按被检索/引用频次抬权/降权/归档。
3. **read-tracking 写护栏**：hermes 后台只能 patch 前台读过的 skill 且「永不删除只归档」。BI-WIKI 的「miner 只建 review、从不直接建页」已是等价护栏，方向一致，无需额外实现。

### 7.2b 真实 LLM 验证 + 修复(2026-07-07)

在 `[测试]` 项目(2 用户)用真实 LLM(qwen3.7-max)跑 `mine_glossary_candidates`(放宽门控 min_users=1):

- ✅ LLM 把 `MLBB` 正确结构化:`aliases=[无尽对决, 决胜巅峰, Mobile Legends]`、`expansions=[mlbb]`、口径 note 到位。
- ⚠️ **发现并修复缺陷**:原逻辑「以客户端候选列表为准、只给 LLM 返回项填结构」,导致口水碎片(`开玩笑呢`/`好的`/`我没有核心数据表`)以裸候选残留。**修复**:LLM 成功时以它返回的词条为准(它省略的即判定为非业务词 → 丢弃);仅 LLM 调用异常时才降级为保留全部裸候选。修复后 7 条噪音候选 → 只剩 1 条 `MLBB`。
- 新增单测覆盖:`test_llm_drops_terms_it_omits`、`test_llm_exception_degrades_to_bare_candidates`(共 12 个用例全绿)。
- **数据观察**:现有项目多为单用户,默认门控 `min_users=2` 会滤掉几乎所有词;真实业务信号集中在 ASCII/缩写(mlbb/dau/zgame/boss)。上线定时挖掘前需积累多用户问答。

### 7.3 手动验证路径

```
POST /api/v1/projects/{pid}/glossary/mine            → {"created": n}
GET  /api/v1/projects/{pid}/reviews?status=open      → type=glossary-term 候选（description 带举证 + json 块）
POST /api/v1/projects/{pid}/reviews/{rid}/resolve {"action":"建词条"} → {"created_slug":"gloss-…"}
GET  /api/v1/projects/{pid}/pages?type=glossary      → 新词条页，body 含库名展开
# 置 SEARCH_REWRITE_ENABLED=true 后，对举证问题走 /search 或 chat，改写器读到新词条并展开
```

### 7.5 glossary 补库映射 enrich（2026-07-07）

**缺口**：miner 的 LLM 只看问题文本、抽不出表名，自动词条的 `expansions`（对应库/前缀）为空——有别名无库映射，改写器展不开成库表标识，价值打折。但库映射本就在 KB 里：`metric` 页 slug=`metric.<代号>.…`、`entity` 页 slug=`<db>.<table>`。

**做法**：从 KB 建代号清单 → 字面匹配词条别名（精确/前缀）→ 回填「对应库/前缀:」行。审阅页一个按钮，**先预览再确认写入**。

| 文件 | 变更 |
|---|---|
| `app/services/glossary/enrich.py` | 新增：`enrich_glossary_expansions` + `GlossaryEnrichResult/Proposal` + 匹配/改写 helper |
| `app/api/routes/glossary.py` | 加 `POST /glossary/enrich?apply=&min_evidence=` |
| `frontend/src/api/{types,client}.ts` | 加 `GlossaryEnrichResult` 类型 + `enrichGlossary()` |
| `frontend/src/pages/Reviews.tsx` | 标题栏「补全词条库映射」按钮 → 预览 Modal（映射表，前缀=黄标需确认）→ 确认写入 |
| `tests/test_glossary_enrich.py` | 代号提取/匹配/body 改写/apply 开关，7 用例全绿 |

**护栏**：只字面匹配不臆造；精确=高置信、前缀=低置信（UI 单独黄标）；无匹配（如公司级「沐瞳」）跳过；预览确认两步；不重建向量索引（改写器直接读 DB）。
**已知坑**：复用 `list_pages` 返回的 Page 改 body 后须清空 `content_hash`，否则 `upsert_page` 按旧 hash 判为未变而跳过写入。
**下一步可选**：把代号清单喂进 miner 的 LLM 结构化步骤，让自动候选**直接自带 expansions**，免去事后 enrich。（已完成，见 §7.6）

### 7.6 miner 自动带库映射（2026-07-07）

把 §7.5 的「下一步可选」做掉了：miner 的 LLM 结构化步骤现在**喂入本项目的库前缀/代号清单**，LLM 直接从清单里挑着填 `expansions`，自动候选**开箱即带库映射**，不必事后 enrich（enrich 保留作已建词条的补写工具）。

| 文件 | 变更 |
|---|---|
| `app/services/glossary/enrich.py` | 提取公共 `build_code_inventory(pages, min_evidence)`，enrich 与 miner 共用 |
| `app/services/glossary/miner.py` | 结构化前建代号清单 → 传入 prompt 的 `{codes}`；`list_pages` 改一次拉全量（顺带取 glossary + 代号） |
| `app/services/ingest/prompt_registry.py` | `glossary_propose`/`_user` 加「expansions 只能从给定清单里挑、清单外一律不填」护栏 + `{codes}` 占位 |
| `tests/test_glossary_miner.py` | 加 `test_code_inventory_fed_into_llm_prompt` |

**真实 LLM 验证**（测试-metric-v1，清单含 mlbb/mcgg/wegame/…）：`无尽对决 → expansions=["mlbb"]` ✅；`某不存在的游戏XYZ → 丢弃、不编造代号` ✅。自动映射与护栏两头都成立。

---

## 8. 阶段 B 落地记录（2026-07-07）

进化点 ④ 阶段 B（自动化）已实现:后台定时器周期性对各项目跑 `propose_and_review`,把阶段 A 的手动闭环变成无人值守。**默认关**,开 `glossary_mining_enabled` + `interval_min>0` 才周期跑。

### 8.1 交付清单

| 文件 | 变更 |
|---|---|
| `app/config.py` | 加 `glossary_mining_check_interval_s`(默认 300,定时器唤醒频率) |
| `app/services/glossary/scheduler.py` | 新增 `ScheduledGlossaryMiner`——逐行仿 `refine/scheduler.py`:进程内 asyncio 定时器,`_loop` 每 `check_interval_s` 醒一次调 `tick`;`tick` 里 `interval_min<=0` 直接 return(关闭),`_last[pid]` 记上次触发单调时间做节流,到点对每个项目调 `propose_and_review` |
| `app/main.py`（lifespan） | 仿 refiner 段构造 miner,依赖用默认 `complete` + `config_from_settings()` + `PromptRegistry`(与手动路由 `glossary.py` 一致,因 `app.state.llm_complete` 从未设置、路由本就回退默认);`app.state.glossary_miner=...`;按开关启动;关闭时 `stop()` |
| `tests/test_glossary_scheduler.py` | 新增 3 个调度语义单测:`interval<=0` 不触发 / 到点建 review / 同窗口内节流不重复。只测调度、不重测挖掘(挖掘见 §7) |

### 8.2 设计要点 / 与 ScheduledRefiner 的差异

- **无 runner 对象**:refine 有 `RefineJobRunner`,glossary 挖掘是模块函数 `propose_and_review`。故 scheduler 直接持有 `repo/llm_complete/llm_config/prompts` + 挖掘参数(lookback/min_freq/min_users/max_candidates/weak_score),tick 里直接调,不经 runner。
- **单次失败不退循环**:`_loop` 吞异常只 log(照抄 refiner),后台任务健壮。
- **护栏不变**:定时器只是"自动按下手动按钮",底层仍是 `propose_and_review`——只建 review、从不直接建页,门控/去重/不臆造全部继承阶段 A。

### 8.3 开启方式（观察质量后再开）

```
GLOSSARY_MINING_ENABLED=true
GLOSSARY_MINING_INTERVAL_MIN=1440      # 每天一轮
# 可选调门控:GLOSSARY_MINING_MIN_FREQ / MIN_USERS / LOOKBACK_DAYS / MAX_CANDIDATES
```

启动日志出现 `scheduled-glossary 已启动 (每 1440 分钟一轮)`;每轮日志 `scheduled-glossary: 项目 X 挖掘出 N 条词条候选`。**验收**(§5.8 阶段 B):开定时后周期性产候选,靠门控 + 去重不重复、不刷屏。

### 8.4 per-project 开关(全局总闸 + 项目级排除)

需求:定时挖掘要能**按项目**决定是否参与。语义定为「**全局是总闸**」(仿 `auto_ingest` 的 None=跟随默认):

- 全局 `GLOSSARY_MINING_ENABLED` 关 → 调度器不启动,谁都不跑(现状不变)。
- 全局开 → 每个项目**默认参与**;给个别项目设 `glossary_mining=False` 可单独排除。
- 字段 `Project.glossary_mining: bool | None`——`None`/`True`=参与,`False`=排除。

| 文件 | 变更 |
|---|---|
| `app/domain/models.py` | `Project` 加 `glossary_mining: bool \| None = None` |
| `app/infra/db/orm.py` + `app/infra/db/base.py` | `ProjectORM` 加列 + `ALTER TABLE projects ADD COLUMN IF NOT EXISTS glossary_mining BOOLEAN`(幂等迁移,仿 auto_ingest) |
| `app/infra/repo_sql.py` + `app/domain/repository.py` | 映射/建项目带上 + 新增 `set_glossary_mining` |
| `app/api/schemas.py` + `app/api/routes/projects.py` | `ProjectCreate/Update` 加字段 + PATCH 分流 |
| `app/services/glossary/scheduler.py` | `tick` 里 `p.glossary_mining is False` 的项目跳过 |
| `frontend/{types.ts,client.ts,pages/Projects.tsx}` | 类型 + `setGlossaryMining` + 项目卡片「词表挖掘」开关 |
| `tests/test_glossary_scheduler.py` | 加 per-project 跳过用例(共 4 个调度语义单测全绿) |

---

## 9. 阶段 C 落地记录（2026-07-08）

进化点 ④ 阶段 C(建词条前后效果度量)已实现。至此 ④ 全线闭环:**能挖(A)、自动挖(B)、按项目控(B+)、能量化(C)**。

### 9.1 度量原理:before(改写关)vs after(改写开)

一个 glossary 词条**只在改写开启时**才生效(rewriter 读 glossary 页,把业务名展开成库标识)。所以在词条**已建好之后**,对该词条的举证问题各跑两次检索:

- **before**:原始查询直接检索(不改写)——≈词条不存在时的检索(这些问题当初正是因为缺这个词条才答不好)。
- **after**:`rewrite_query(force=True)` 改写后检索(绕过全局开关强制改写)——新词条已在 glossary 里,能被展开成库标识。

> 为什么 before 用「原查询」而非「改写关的历史态」:度量发生在**建词条之后**,此时若也开改写,词条已存在 → before==after,无法隔离。改写关的原查询正好隔离出「这个词条 + 改写」带来的增量。(§8.2 同款隔离思路)

### 9.2 指标(纯确定性,不调裁判 LLM)

| 指标 | 含义 |
|---|---|
| `top_score` | 该问题检索结果的最高分(检索置信度) |
| `recall` | 检索页 slug 是否命中该词条 `expansions` 派生的 glob(如 `mlbb`→`*mlbb*`);无 expansions → None |

聚合出 `before_avg_top / after_avg_top` 与 `before_recall / after_recall`,逐题明细带 `rewritten` 和 before/after 的 refs。**答案质量的 LLM 裁判不在这里做**——那是自进化点 ② 的活;阶段 C 只测「检索层」的增量,零 LLM 成本、可确定性复现。

### 9.3 交付清单

| 文件 | 变更 |
|---|---|
| `app/services/glossary/measure.py` | 新增 `measure_glossary_impact` + `GlossaryImpactResult/QuestionImpact` + `_globs_from_expansions`/`_expansions_from_body`/`_top_and_hit` helper。复用 `retrieve_context` + `rewrite_query(force=True)` |
| `app/api/routes/glossary.py` | 加 `POST /projects/{pid}/glossary/measure`(入参 `questions[]` + 可选 `slug`/`expansions`) |
| `tests/test_glossary_measure.py` | glob/body 解析纯函数 + before/after 集成(库标识页只在改写后被检索到 → recall 0→1)+ 无 expansions 时 recall=None,4 用例全绿 |

### 9.4 手动验证 / 用法

```
POST /api/v1/projects/{pid}/glossary/measure
  { "questions": ["无尽对决 的日活", ...], "slug": "gloss-无尽对决" }
→ { before_avg_top, after_avg_top, before_recall, after_recall, items:[{question,rewritten,before_top,after_top,before_hit,after_hit,before_refs,after_refs}] }
```

举证问题从对应的 `glossary-term` review 的 `search_queries`/`example_questions` 取;`slug` 指向已建的 glossary 页,自动读其「对应库/前缀:」行作为 recall 判据。把返回的 before/after 数值抄进本表即完成"量化提升"。

### 9.5 下一步(接自进化点 ②)

阶段 C 是「回归度量」的最小雏形——手动对固定举证问题比分数。**自进化点 ②**(从真实问答自动长评测集)做好后,可把这套 before/after 度量自动化:建词条 → 自动重跑举证问题 → 把提升写进 `EvalRun`,并把「答得好」的问答沉淀成回归题防回归。

---

## 10. 自进化点 ① 落地方案:eval → refine 靶向闭环（可动手）

> 状态:设计稿（待实现）。这是 §4 实施顺序里的第二个落地点——接上「最可惜的开环」:eval 答完题、打完分、全量落库,**分数无人消费**;refine 有建页/提炼能力却**盲扫全量、不知往哪使劲**。本节把两者接起来:让 eval 的失败信号**靶向**驱动 refine,补对地方。

### 10.1 一句话原理

eval 每轮已经逐题算出 `score`(0-100 裁判分)+ `recall_hit`(金标页是否被检索到),并聚合出 `folder_scores`(各类别均分/召回率)。这些**失败信号直接指向知识库的缺口**:某题召回没命中金标 → 缺页或页不可检索;某题检索到了页但答分低 → 页在但内容不够;某类别持续低分 → 该领域知识薄弱。
**读最近一次 eval 运行的逐题结果 → 归类出「薄弱点」→ 对每个薄弱点建一条 review(缺页→建页 / 弱答→富化 / 弱类→靶向提炼)→ 过 review 审批 → 补页/富化 → 下一轮 eval 分数抬升。**
对应 hermes 的「后台评审要 ACTIVE,不能只报告不行动」+ completeness critic「还缺什么就去补什么」;护栏依旧是 BI-WIKI 现成的 review 审批。

### 10.2 闭环全景

```
eval 运行(EvalRun + 逐题 EvalResult,已全量落库)
   │  ① 取该项目最近一次 status=done 的运行(定时或手动产生)
   ▼
薄弱点分析 analyzer（纯确定性,不调 LLM）
   │  ② 逐题分类:
   │     缺页  = recall_hit==False 且 item 有 expected_slugs（金标没被检索到)
   │     弱答  = recall_hit==True 但 score < weak_score（页在、答不好)
   │     弱类  = folder_scores[folder].avg 连续 N 轮 < weak_folder_score
   │  ③ 去重:已被现有 open review 覆盖的(同题/同页)跳过（护栏）
   │  ④ 幂等:该 run 已处理过则跳过(记 last_run 单调游标)
   ▼
逐薄弱点建 review
   │  缺页 → ReviewItem(type="missing-page", options=["建页","忽略"],
   │          search_queries=[失败问题], pages=expected_slugs, 举证写进 description)
   │  弱答 → ReviewItem(type="enrich-page", options=["富化","忽略"],
   │          pages=[该题检索到的 refs slug], description=失败问题 + 当前答案 + 裁判理由)
   │  弱类 → ReviewItem(type="suggestion", options=["靶向提炼","忽略"], 说明该类别持续低分)
   ▼
review 队列(人工审批 = 护栏)
   │  ⑤ resolve「建页」→ 现成 apply_create_page（零新增基础设施)
   │     resolve「富化」→ apply_enrich_page（阶段 B 新增:对指定页追加/触发靶向 refine)
   ▼
补页 / 富化页(建边 + 向量化)
   │  ⑥ 下一轮 eval 对同题:金标命中 / 答分抬升
   ▼
recall_rate ↑ / avg_score ↑（度量天然:再跑一次 eval 即量化，见 §10.8）
```

### 10.3 失败信号如何归类(analyzer,纯确定性)

对最近一次 `done` 运行的每条 `EvalResult`,结合其 `EvalItem`(取 `expected_slugs`):

| 薄弱点 | 判据 | 动作 | 复用 |
|---|---|---|---|
| **缺页** missing-page | `recall_hit is False` 且 item `expected_slugs` 非空 | 建「建页」review,`pages=expected_slugs`(金标 slug 即目标页名) | 现成 `apply_create_page` |
| **弱答** weak-answer | `recall_hit is True`(或无金标)且 `score is not None and score < weak_score` | 建「富化」review,`pages=refs 里 slug`(页在、内容不够) | 阶段 B `apply_enrich_page` |
| **弱类** weak-folder | 最近 `min_runs` 轮该 `folder_scores[f].avg` 均 `< weak_folder_score` | 建「靶向提炼」suggestion,提示对该文件夹涉及的页跑 refine | 阶段 B 触发 scoped refine |

- **只读、不改 eval**:analyzer 是 eval 结果的纯消费者,不改 `EvalRunner`/裁判逻辑。
- **无金标的题**:`recall_hit is None`(无 `expected_slugs`/`recall_goal`)只能看 `score`,只归到「弱答」,不进「缺页」(没有金标就不知道该建哪页)。
- **弱类要历史**:跨 `min_runs` 轮才判「持续低分」,滤掉单轮抖动——**这是「不固化临时性失败」的护栏**(照抄 hermes)。单轮的低分交给缺页/弱答两条逐题信号处理。

### 10.4 组件与文件落点

**新增模块 `app/services/eval/feedback.py`**(放 eval 包内——它是 eval 结果的消费者;逐行仿 `glossary/miner.py` 的 mine/propose 二段式)

```python
class WeakPoint(BaseModel):
    kind: str                    # missing-page | weak-answer | weak-folder
    question: str = ""           # 触发的失败问题(缺页/弱答)
    folder: str = ""
    target_slugs: list[str] = [] # 缺页=expected_slugs;弱答=refs slug;弱类=该类涉及页
    score: float | None = None
    reason: str = ""             # 裁判理由/召回明细,写进 review.description 做举证

async def analyze_run(*, store, run_id, weak_score, ...) -> list[WeakPoint]:
    """读 EvalRun + 逐题 EvalResult(+ 对应 EvalItem 金标)→ 归类薄弱点。纯确定性,不调 LLM。"""

async def propose_reviews(*, repo, store, project_id, run_id, cfg) -> int:
    """analyze_run → 去重(对 open reviews)→ 逐薄弱点 create_review。返回新建 review 数。"""
```

| 文件 | 变更 | 阶段 |
|---|---|---|
| `app/services/eval/feedback.py` | 新增 `WeakPoint` + `analyze_run` + `propose_reviews`(去重/幂等) | A |
| `app/api/routes/evals.py`(或 `glossary.py` 旁新路由) | 加 `POST /projects/{pid}/eval/runs/{run_id}/feedback` → `propose_reviews` → `{"created": n}`(手动触发,先于定时器,便于验证) | A |
| `app/api/routes/reviews.py` | 缺页动作已被 `_CREATE_ACTIONS={"建页"}` 覆盖,直接复用;弱答加 `_ENRICH_ACTIONS={"富化","Enrich"}` 分流到 `apply_enrich_page` | A(建页)/ B(富化) |
| `app/services/review_apply.py` | 新增 `apply_enrich_page`:对 `review.pages` 指向的现有页,追加缺口说明 / 触发对该页的靶向 refine,再重索引 | B |
| `app/services/refine/agent.py` | `run_refine`/`run_modeling` 增加**按 slug 限定范围**入参(现只有 `max_clusters/max_tables` 限量,不能靶向),供弱类/弱答复用 | B |
| `app/services/eval/feedback_scheduler.py` | 新增 `ScheduledEvalFeedback`——仿 `ScheduledRefiner`:每 `check_interval_s` 醒,对每个项目取最近 done 运行,`last_run` 游标去重,调 `propose_reviews` | C |
| `app/main.py`(lifespan) | 仿 refiner/glossary 段构造并按开关启动 `ScheduledEvalFeedback`,`app.state.eval_feedback=...`,关闭 `stop()` | C |
| `app/config.py` | 加 `eval_feedback_*` 配置项(见 §10.6) | A(阈值)/ C(定时) |
| `app/domain/models.py` 等 | (可选)`Project.eval_feedback: bool\|None` per-project 开关,仿 §8.4 glossary_mining | C |
| `tests/test_eval_feedback.py` / `..._scheduler.py` | 归类/去重/幂等单测 + 建页 review 集成 + 调度语义单测 | A/C |

### 10.5 与现成机制的复用(几乎零新增基础设施)

- **建页**:缺页 review 的 `type="missing-page"` + action`"建页"`**已经**走 `apply_create_page`(`_CREATE_ACTIONS` 里有「建页」),`pages=expected_slugs` 即目标页名。阶段 A **不需要任何新建页代码**。
- **review 队列/审批/前端**:`reviews.py` + `Reviews.tsx` 现成,新 review type 自动出现在队列里(前端按 `options` 渲染按钮)。
- **度量**:不需要像 glossary 阶段 C 那样单独写 measure——**再跑一次 eval 就是度量**(`recall_rate`/`avg_score`/`folder_scores` 原生对比,见 §10.8)。
- **调度模板**:`ScheduledEvalFeedback` 与 `ScheduledRefiner` 结构一致(start/stop/_loop/tick + `_last` 节流),只是 tick 里读 eval 运行而非直接跑作业。

### 10.6 配置项(`app/config.py`,仿 refine/eval/glossary 命名)

| 键 | 默认 | 说明 |
|---|---|---|
| `eval_feedback_enabled` | `false` | 总开关(定时器) |
| `eval_feedback_interval_min` | `0` | 定时间隔(0=只手动) |
| `eval_feedback_check_interval_s` | `300` | 定时器唤醒频率 |
| `eval_feedback_weak_score` | `60` | 答分低于此判「弱答」 |
| `eval_feedback_weak_folder_score` | `60` | 类别均分低于此(且连续 N 轮)判「弱类」 |
| `eval_feedback_min_runs` | `2` | 「弱类」需连续几轮低分(滤抖动护栏) |
| `eval_feedback_max_reviews` | `20` | 每轮最多建多少 review(控噪音) |
| `eval_feedback_auto_build` | `false` | ⚠️ 设计岔口:`false`=一律只建 review(与 glossary 一致、推荐);`true`=高置信缺页自动建页(§3 原构想),需谨慎 |

### 10.7 护栏(照抄 hermes + 对齐 glossary 的克制)

1. **人工审批**:feedback 只建 review,**从不直接补页/富化**(默认 `auto_build=false`)。最终护栏,BI-WIKI 现成。
2. **弱类需历史**:`min_runs` 轮持续低分才算,滤单轮抖动——不把「某次答砸了」固化成「这块知识永远薄弱」。
3. **去重**:对 open review 去重(同失败问题 / 同目标页),不刷屏、不重复建。
4. **幂等**:`last_run` 游标,同一 eval 运行只处理一次(定时器反复醒也不会重复建)。
5. **不臆造**:analyzer 纯确定性,只搬 eval 已有的题/页/分/理由进 review 做举证,不生成内容(生成留给审批后的 refine/建页)。
6. **配置默认关**:`enabled=false` + `interval_min=0`,先手动跑观察质量再开定时。
7. **可回滚**:补出的页是普通 page,走 `PageRevision`,建错可删/改。

### 10.8 度量(接自进化点 ②,几乎免费)

eval 本身就是度量器:
- **前**:记下触发闭环那次运行的 `recall_rate` / `avg_score` / 对应 `folder_scores`。
- **审批补页/富化后**:对**同一评测集/文件夹**再跑一次 eval,对比同题 `recall_hit` 与 `score`。
- 缺页闭环的期望:失败题 `recall_hit` False→True、`score` 抬升;`folder_scores[该类].recall/avg` 上移。
- 把 before/after 抄进 §6 进度日志,即完成「量化提升」。进一步自动化(闭环触发后自动重跑并写回 `EvalRun`)与自进化点 ② 合流。

### 10.9 分阶段实施步骤

- **阶段 A(手动闭环,先跑通,只做缺页)**:`feedback.analyze_run` + `propose_reviews`(仅 missing-page 归类 + 去重/幂等)+ 手动触发路由 + 复用 `apply_create_page`。**验收**:构造/取一个 `recall_hit=False` 且有 `expected_slugs` 的运行 → POST feedback → review 队列出现「建页」候选(description 带失败问题+召回明细举证)→ 前端点「建页」→ 目标页生成 → 重跑 eval 该题召回命中。**零新增建页代码。**
- **阶段 B(弱答富化 + 靶向 refine)**:analyzer 加 weak-answer/weak-folder 归类;`apply_enrich_page` + reviews 富化动作;`RefineAgent` 加按 slug 限定范围入参。**验收**:弱答题产「富化」review → 审批 → 目标页被富化/重索引 → 重跑该题分数抬升。
- **阶段 C(自动化)**:`ScheduledEvalFeedback` + main.py 接线 + 配置项 + (可选)per-project 开关。**验收**:开定时后,每有新 done 运行即产靶向 review,靠去重/幂等/`max_reviews` 不重复、不刷屏。
- **阶段 D(度量固化,接 ②)**:闭环触发后自动重跑受影响评测集,把 before/after 写回 `EvalRun`/进度日志;「答得好」的问答沉淀成回归题(自进化点 ②)。

### 10.10 测试要点

- 单测 `analyze_run`:构造带 `recall_hit=False`+金标 / `recall_hit=True`+低分 / 无金标 / 跨轮弱类的假运行,验证三类归类边界(尤其无金标不进缺页、单轮低分不进弱类)。
- 单测 `propose_reviews`:去重(已有 open review 不重建)、幂等(同 run 不重复)、`max_reviews` 截断。
- 集成:低召回运行 → propose → resolve(建页)→ 目标 slug 页生成、建边+向量化。
- 单测 `ScheduledEvalFeedback`:`interval<=0` 不触发 / 有新 done 运行才处理 / `last_run` 游标不重复处理 /(可选)per-project 跳过。

---

## 11. 阶段 A 落地记录（2026-07-08）

进化点 ①(eval→refine 靶向闭环)阶段 A(手动闭环,仅缺页)已实现并通过测试。**只建 review、从不直接补页**——沿用 glossary 的护栏基调;analyzer 纯确定性、不调 LLM,只把 eval 已有的失败信号搬进 review 做举证。

### 11.1 交付清单

| 文件 | 变更 |
|---|---|
| `app/services/eval/feedback.py` | 新增 `WeakPoint`(kind/question/folder/target_slugs/score/ref_slugs)+ `analyze_run`(读 done 运行逐题结果,`recall_hit is False` 归 missing-page,金标从对应 `EvalItem.expected_slugs` 取)+ `propose_reviews`(对 open missing-page review 去重 → 建「建页」review)+ `_build_description`(失败问题+召回目标+实际检索到什么)|
| `app/api/routes/evals.py` | 加 `POST /projects/{pid}/eval/runs/{run_id}/feedback` → `propose_reviews` → `{"created": n}`;加 `FeedbackResult` schema |
| `app/config.py` | 加 `eval_feedback_*` 8 项(enabled/interval/weak_score/min_runs/max_reviews/auto_build 等;定时/弱答项留阶段 B/C)|
| `tests/test_eval_feedback.py` | 归类边界(True/None 不进缺页)+ 未完成/不存在运行返回空 + 去重 + `max_reviews` 截断 + 集成(缺页 review 走 `apply_create_page` → concept 页生成),5 个用例全绿 |

### 11.2 关键设计决策

- **复用 `_TYPE_MAP["missing-page"]="concept"` + `_CREATE_ACTIONS` 含「建页」**:缺页 review 直接走现成 `apply_create_page`,**建页侧零新增代码**。
- **`recall_hit is False` 才算缺页**:`None`(无金标)/ `True`(命中)一律跳过——没金标就不知道该建哪页。
- **金标 slug 进 `review.pages`**:作召回目标写进 review 供人工参照;失败问题进 `search_queries`(建页时落「## 可深挖」)+ 作 title。
- **去重 = 幂等**:按失败问题文本对 open missing-page review 去重,同一运行反复消费不重复建(阶段 C 定时器再叠 `last_run` 游标)。
- **默认 review-only**:`eval_feedback_auto_build=false`(§10.6 岔口),与 glossary 一致;自动建页留阶段 B+。

### 11.3 手动验证路径

```
POST /api/v1/projects/{pid}/eval/runs/{run_id}/feedback  → {"created": n}
GET  /api/v1/projects/{pid}/reviews?status=open          → type=missing-page 候选(description 带失败问题+召回明细)
POST /api/v1/projects/{pid}/reviews/{rid}/resolve {"action":"建页"} → 建 concept 页
# 补页后对同一评测集重跑 eval,对比该题 recall_hit False→True(§10.8 度量)
```

### 11.4 下一步(阶段 B)

analyzer 加 weak-answer(`recall_hit=True` 但 `score < weak_score` → 富化)/ weak-folder(跨 `min_runs` 轮持续低分)归类;`review_apply.apply_enrich_page` + reviews「富化」动作;给 `RefineAgent.run_refine/run_modeling` 补**按 slug 限定范围**入参(现只有 `max_clusters/max_tables` 限量,不能靶向)。

---

## 12. 阶段 B 落地记录（2026-07-08）

进化点 ①(eval→refine 靶向闭环)阶段 B 已实现 **weak-answer(弱答)** 这一路:检索到了页但答分低 → 靶向富化那些页。仍**只建 review、不直接富化**,人工点「富化」才落改动。**weak-folder(弱类)+ RefineAgent 按 slug 靶向**因需跨轮历史 + 改 refine 签名,拆到阶段 B 剩余(见 §12.4),不阻塞弱答闭环。

### 12.1 交付清单

| 文件 | 变更 |
|---|---|
| `app/services/eval/feedback.py` | `WeakPoint` 加 `reason`;`analyze_run` 加 `weak_score` 入参 + weak-answer 归类(`recall_hit` 非 False 且 `score < weak_score` 且有 refs → 靶向 refs;缺页优先);`_build_description` 按 kind 分支;`_KIND_REVIEW` 映射 kind→(review 类型,动作);`propose_reviews` 按 `(类型,问题)` 去重、分类型建「建页」/「富化」review |
| `app/services/review_apply.py` | 新增 `apply_enrich_page`:给 `review.pages[0]` 现有页追加「## 评测反馈:待补充」段(失败问题+裁判理由)→ 清 `content_hash`(§7.5 坑)→ `upsert_page` + 重建边 + 重索引;目标页不存在 → 退化 `apply_create_page` |
| `app/api/routes/reviews.py` | 加 `_ENRICH_ACTIONS={"富化","Enrich"}`,`resolve_review` 分流到 `apply_enrich_page`(置于建页分支之前) |
| `app/api/routes/evals.py` | feedback 路由传 `weak_score=s.eval_feedback_weak_score` |
| `tests/test_eval_feedback.py` | 加 weak-answer 归类边界(高分/无 refs/无分不进、缺页优先)+ enrich review 建 + 按类型去重 + `apply_enrich_page` 追加段/不新建页/bump 版本 + 目标缺失退化建页,共 9 个用例全绿 |

### 12.2 关键设计决策

- **每题至多归一类,缺页优先**:`recall_hit is False` → 缺页;否则 `score < weak_score` 且**有检索到的页** → 弱答。低分但一个页都没检索到 → 无页可富化,跳过(交缺页/人工)。
- **弱答靶向「检索到的页」而非金标**:弱答说明页在、内容不够,富化的正是那几个 refs 页(`target_slugs = ref_slugs`)。
- **富化 = 追加缺口段 + 重索引**(确定性、可测、可回滚):把失败问题 + 裁判理由落进页,使下轮该问题更易召回、并给人工指路;**不调 LLM 改写正文**(那步更重,留作可选增强)。走 `PageRevision`,可回滚。
- **按 (类型, 问题) 去重**:同一失败问题在缺页/弱答两类下互不串;同类反复消费不重复建(阶段 C 定时器再叠 `last_run` 游标)。

### 12.3 手动验证路径(弱答)

```
POST /api/v1/projects/{pid}/eval/runs/{run_id}/feedback  → {"created": n}(含弱答产的 enrich-page)
GET  /api/v1/projects/{pid}/reviews?status=open          → type=enrich-page 候选(pages=待富化页)
POST /api/v1/projects/{pid}/reviews/{rid}/resolve {"action":"富化"} → 该页追加「评测反馈:待补充」段 + 重索引
# 富化后对同一评测集重跑 eval,对比该题 score 抬升(§10.8 度量)
```

### 12.4 阶段 B 剩余(未做)

- **weak-folder(弱类)**:需读最近 `eval_feedback_min_runs` 轮 done 运行的 `folder_scores[f].avg`,连续低于 `eval_feedback_weak_folder_score` 才判——`analyze_run` 现只读单个 run,要加跨轮历史读取。
- **RefineAgent 按 slug 靶向**:弱类/更强的弱答富化想触发对特定页/簇的 refine,但 `run_refine/run_modeling` 现仅有 `max_clusters/max_tables` 限量、不能按 slug 限定范围,需补入参。
- 配置 `eval_feedback_weak_folder_score/min_runs/auto_build` 已在 §11 阶段 A 一并加好,待这两项落地时消费。

---

## 13. refine 打通:RefineAgent 按 slug 靶向（2026-07-08）

把 §12.4 的关键使能项做掉了:refine 现在能**按 slug 只提炼指定页**——eval 失败信号(弱答/弱类)由此可触发对薄弱页的靶向 refine,而非盲扫全库。顺带修掉一个让 modeling 完全失效的调试残留 bug。

### 13.1 交付清单

| 文件 | 变更 |
|---|---|
| `app/services/refine/agent.py` | `run_refine` / `run_modeling` / `run_metric_modeling` 各加 `only_slugs: set[str]\|None`:流式取候选后按 slug 过滤(metric 的 `related_index` 仍按全量建,保「同卡片相关」完整)。空/None=全量,行为不变。**修 bug**:`run_modeling` 里 `i = 0` 后紧跟的 `i = 644`(调试残留)删除——它让建模从第 644 张表起步,少于 644 张时一张都不建、`modeled` 恒为 0 |
| `app/services/refine/runner.py` | `RefineJobRunner.schedule`/`_run` 加 `only_slugs: list[str]\|None`,存进 `Job.payload["slugs"]`,`set()` 后传给三个 run 方法 |
| `app/api/routes/refine.py` | `POST /refine` 加可选 body `{slugs: []}`,穿透到 `runner.schedule(only_slugs=…)`;governance 模式忽略 slugs |
| `tests/test_refine_governance.py` | 加 `test_run_modeling_only_slugs_targets_subset`(3 表只建 1 张、LLM 只对目标调、其余无 semantic_model);原 `test_run_modeling_writes_semantic_model` 因 i=644 修复转绿 |

### 13.2 设计要点

- **过滤在流式读取之后、排序/限流之前**:与现有 `max_tables/max_clusters` 限流正交,可叠加(靶向 + 限流)。
- **metric 的 related_index 保全量**:靶向只缩小「要建模的指标」集合,但「同卡片相关指标」上下文仍从全量推,避免靶向导致相关性丢失。
- **契约不变**:`only_slugs` 缺省即旧行为;governance(纯规则、非逐页)不吃 slugs。

### 13.3 下一步(接 feedback 那头)

管子已通,但 `apply_enrich_page` 目前仍是「追加缺口段」的轻量实现。把 feedback 接到靶向 refine 的方式(下一步决策点):
- 弱答/弱类 review 的「富化/靶向提炼」动作 → **调度一个 `mode=modeling`(或 refine)、`slugs=目标页` 的 refine 作业**(异步,复用 `RefineJobRunner`),而非在 resolve 请求里同步跑重 LLM。
- 这会把 enrich 的返回从「页 slug」变成「job id」(语义从同步建改为异步作业),需相应调整 review resolve 的返回约定——留作下一步专门接线。

---

## 14. 接 feedback→refine + 弱类 + 端到端（2026-07-08）

把 §13 打通的靶向 refine 接到了 feedback 那头,并补齐弱类(weak-folder)与端到端测试。至此 eval→refine 闭环从「失败信号」一路贯通到「针对性富化知识库」。

### 14.1 交付清单

| 文件 | 变更 |
|---|---|
| `app/services/refine/agent.py` | `__init__` 加 `self._focus_hint` + `_hint_block()`;`run_refine`/`run_modeling`/`run_metric_modeling` 加 `focus_hint` 入参并落到实例;三个 LLM 调用点(`_model_one_table`/`_model_one_metric`/`_refine_cluster`)在 user prompt 尾拼「重点补足以下评测问题」段。每 job 新建 agent 实例,实例级 hint 无并发串扰 |
| `app/services/refine/runner.py` | `RefineJobRunner` 改用 `llm_complete_provider`(缺省 default_complete,测试可注入 fake,与 eval/ingest runner 一致);`schedule`/`_run` 加 `focus_hint`,存 `Job.payload`,传给三个 run 方法 |
| `app/api/routes/reviews.py` | 富化动作抽出 `_resolve_enrich`:按 `review.pages[0]` 页类型分派——entity→modeling、metric→metric_modeling,**调度带 hint(失败问题)、slugs 限定目标页的靶向 refine 作业**;其余类型或无 runner→退化 `apply_enrich_page` 追加段。`ReviewResolveResult` 加 `job_id` |
| `app/services/eval/feedback.py` | `analyze_run` 加 `weak_folder_score`/`min_runs` + `_weak_folders`:跨最近 `min_runs` 轮 done 运行,某 folder avg 持续低 → weak-folder 薄弱点(靶向该类本轮检索页并集);`_KIND_REVIEW` 弱类复用 enrich-page/富化;`propose_reviews` 穿透两参数;`_build_description` 加弱类分支 |
| `app/api/routes/evals.py` | feedback 路由传 `weak_folder_score`/`min_runs` |
| `tests/conftest.py` | app fixture 挂 `app.state.refine_runner`(用 fake llm provider),使闭环测试可注入 |
| `tests/test_eval_feedback.py` | 加弱类归类(持续低分才判)+ 数据不足不判(护栏)|
| `tests/test_eval_feedback_e2e.py`(新) | 经 API 全链路:feedback→缺页建页 + 弱答富化调度靶向 refine 作业→轮询作业完成→semantic_model 写回 entity + 断言失败问题 hint 到达 LLM |

### 14.2 关键设计决策

- **富化按页类型分派**:只有 entity/metric 页有 in-place 建模器(modeling/metric_modeling),这两类走**异步靶向 refine 作业**;concept/finding 等无建模器的页退化为轻量「追加缺口段」。避免对不可建模的页空跑 refine。
- **focus_hint = 失败问题**:靶向 refine 不再是通用重建模,而是带着「这个问题此前没答好」的上下文去补足对应页——LLM prompt 尾部注入,三个 run 方法统一穿透。
- **resolve 返回契约扩展**:`ReviewResolveResult` 新增 `job_id`;富化(entity/metric)返回 `job_id`(异步作业)、`created_slug=None`;建页/建词条/富化兜底仍返回 `created_slug`。向后兼容(旧字段保留)。
- **弱类跨轮护栏**:连续 `min_runs` 轮 avg 均低于阈值才判,数据不足不判——滤单轮抖动,不把「某轮考砸」固化成「该类永远薄弱」。弱类复用 enrich-page/富化,靶向该类本轮检索到的页并集。
- **runner 用 provider**:顺带把 `RefineJobRunner` 的硬接 `default_complete` 改为 provider,和 eval/ingest runner 统一,闭环才可在测试里注入 fake llm(否则会真打网络)。

### 14.3 现状:自进化① 闭环已贯通

```
eval 运行(失败信号) → feedback.analyze_run(缺页/弱答/弱类) → propose_reviews(建页/富化 review)
  → 人工审批(护栏) → resolve:建页 apply_create_page / 富化 调度带 hint 的靶向 refine 作业
  → refine modeling 针对失败问题补足该页 → 重跑 eval 量化提升(§10.8)
```

### 14.4 下一步

- **阶段 C**:`ScheduledEvalFeedback` 定时器——每有新 done 运行自动跑 `propose_reviews`,`last_run` 游标去重(§10.9 阶段 C)。
- **富化兜底增强(可选)**:concept/finding 等非建模页目前只追加缺口段;可让其也走 `mode=refine`(聚类提炼)带 hint,或引入 in-place LLM 改写。
- **弱类分派**:弱类 review 的 `pages` 可能混类型,`_resolve_enrich` 现按首个页类型分派(只处理同类型子集)——如需全覆盖,可按类型分组多次调度。

---

## 15. 自进化点 ③ 落地方案:用户 / 团队画像（可动手）

> 状态:设计稿（待实现）。这是 §4 实施顺序里的第三个落地点,也是 greenfield 收益最大、护栏最需小心的一个(§3-③)。④/① 的产物是 KB 页、天然走 review + `PageRevision` 护栏;③ 的产物是 **per-user profile**,直接改变每次回答的行为,**没有现成的 review 护栏**——护栏要另设。对应 hermes 的 **MEMORY(你是谁 / 现状)+ Honcho 辩证**:后台定期从历史对话提炼「这个人是谁」,注入 system prompt,让回答越来越懂人。

### 15.0 关键决策记录（本轮拍板)

| 决策点 | 选择 | 理由 |
|---|---|---|
| **存储位置** | **专用表 `UserProfile`**(owner_uid + project_id 为键) | 结构化、易查询、易加 per-field 生命周期;不污染 KB 检索(§1 结构性差异:画像是「记忆」不是「知识」,不该混进被检索的 KB)。代价=走一遍建表迁移(仿 §8.4)。 |
| **护栏基调** | **自动沉淀 + 用户可见可纠偏** | 贴近 hermes memory 的「自动但可覆盖」:后台按 cadence 自动更新,但用户能在前端看到并编辑/关闭自己的画像。比逐条 review 更顺滑(画像是 per-user 高频软信号,逐条审批过重、且审批者未必是本人),又保留了纠偏与退出通道。 |

### 15.1 一句话原理

同一个 `owner_uid` 的历史问答里,**稳定地**透露出「他是谁、常问什么域、习惯用什么口径/术语、想要什么风格的答案」。
**后台每 N 轮(cadence 门控)读某 uid 最近对话 → LLM 提炼出稳定画像(角色/领域/术语/风格)→ 存 `UserProfile` 表 → 下次该 uid 提问时注入 `_system_prompt()` → 回答更贴他的语境。** 用户在前端可见、可改、可关。
护栏核心(照抄 hermes 的克制):**只沉淀稳定的东西,「某次问过 X」绝不固化成「永远关心 X」**。

### 15.2 闭环全景

```
真实问答(Conversation[owner_uid] / Message,已全量落库)
   │  ① 按 owner_uid 聚合最近 N 天 / M 轮对话(list_conversations(owner_uid) → list_messages)
   ▼
cadence 门控（护栏:不到 min_turns 轮不提炼,滤噪音/省成本)
   │  ② 距上次提炼新增对话轮数 < min_turns → 跳过
   ▼
画像提炼 profiler（LLM,带「上一版画像」做辩证增量)
   │  ③ 输入:近期问答摘要 + 现有 profile;输出:角色/领域/术语/风格 的**稳定项**
   │  ④ 稳定性判据(护栏):只保留跨 ≥min_support 次对话反复出现的信号;
   │     一次性/矛盾/临时的丢弃;置信度低的标 tentative 不注入
   ▼
UserProfile 表(upsert,带 version + updated_at + source_turn 游标)
   │  ⑤ 保留历史版本(profile_revision,可回滚,仿 PageRevision 思路)
   ▼
注入 `_system_prompt(repo, project_id, context, user_profile=...)`
   │  ⑥ 渲染进 chat/system prompt 的「用户背景」段(篇幅受限、明确标注为背景非事实)
   ▼
回答更懂人（度量:接自进化点 ② 的问答质量,或 A/B 有无画像的答分)
   ▲
   │  用户可见可纠偏(前端「我的画像」:查看 / 编辑 / 锁定某项 / 关闭)——护栏
```

### 15.3 什么进画像 / 什么不进（稳定性判据 = 核心护栏)

画像分四类字段(都可为空,拿不准就少写):

| 字段 | 含义 | 例 |
|---|---|---|
| `role` | 角色/岗位/团队 | 「MLBB 项目的数据分析师」 |
| `domains` | 常问领域/主题 | 「用户留存、付费、对局时长」 |
| `terms` | 习惯口径/术语/简称(个人级,区别于团队级 glossary) | 「他说『大盘』指全量 DAU 不含新增」 |
| `style` | 偏好答案风格 | 「要 SQL 就给 SQL、先结论后解释、别太啰嗦」 |

**进画像(稳定信号)**:跨 **≥ `min_support` 次不同对话**反复出现;与现有画像不矛盾;能从问答里举证。
**不进(临时信号,护栏)**:
- **单次/低频**:只在一次对话里出现 → 丢弃(不把「今天问了留存」固化成「总关心留存」)。
- **矛盾/漂移**:与上一版画像冲突且新证据不足 → 保留旧值,新信号标 `tentative` 不注入,等再次出现才转正。
- **敏感/隐私**:不提炼与业务无关的个人信息(护栏,prompt 明确禁止)。
- **团队级词汇**:反复出现的**团队**业务词属于 glossary(自进化点 ④),不塞进个人 `terms`——两者分工:glossary=团队共享词表(进检索改写),profile=个人口径/风格(进 system prompt)。

> 与 hermes 的对应:hermes memory「只记稳定的你」+ Honcho「辩证式更新(拿新证据挑战旧画像)」。§15.4 的 `version`/`source_turn` 游标 + `tentative` 标记就是这套辩证的落地。

### 15.4 存储:`UserProfile` 专用表

`app/domain/models.py` 新增(纯 Pydantic domain 模型):

```python
class UserProfile(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    project_id: UUID
    owner_uid: str                              # 主键语义:(project_id, owner_uid) 唯一
    role: str = ""
    domains: list[str] = Field(default_factory=list)
    terms: list[dict] = Field(default_factory=list)   # [{term, meaning}] 个人口径
    style: str = ""
    tentative: dict = Field(default_factory=dict)     # 未转正的候选信号(不注入,等复现)
    enabled: bool = True                        # 用户可关:False 则不注入(护栏)
    locked_fields: list[str] = Field(default_factory=list)  # 用户锁定的字段,自动提炼不覆盖(纠偏)
    version: int = 0                            # 每次自动/手动更新 +1
    source_cursor: str = ""                     # 上次提炼消费到的最新 message id/时间(增量+幂等)
    updated_at: datetime = Field(default_factory=utcnow)
    updated_by: str = "profiler"                # profiler | user(区分自动 vs 用户编辑)
```

- **建表迁移**:`ProfileORM` + `CREATE TABLE IF NOT EXISTS` / 幂等列迁移,**逐行仿 §8.4 的 `glossary_mining` 加列做法**(`app/infra/db/orm.py` + `base.py`)。唯一约束 `(project_id, owner_uid)`。
- **仓储方法**(`repository.py` + `repo_sql.py`):`get_user_profile(project_id, owner_uid)` / `upsert_user_profile(profile)` / (可选)`list_user_profiles(project_id)`。
- **版本历史**(可回滚护栏):最简做法——`ProfileRevision` 表存每版快照(仿 `PageRevision`);或先只留 `version` 字段 + 审计日志,阶段 B 再补完整 revision。

### 15.5 注入:`_system_prompt` 加 `user_profile`

§2.1 已点明这是最干净的钩子。改动:

```python
# app/services/chat.py:36
async def _system_prompt(repo, project_id, context, user_profile: str = "") -> str:
    return await PromptRegistry(repo).render(
        project_id, "system", {"context": context, "user_profile": user_profile}, "chat",
    )
```

- **prompt 模板**(`chat/system`)加 `{user_profile}` 占位,渲染成一段**明确标注为「用户背景(供参考,非事实来源)」**的文字,置于「仅依据知识库回答」铁律**之后**——画像只影响**风格/口径/侧重**,不能凌驾「不编造、以 KB 为准」的核心约束(防画像被当成事实来源)。空画像 → 占位渲染为空,行为与今天完全一致。
- **`chat_stream` 取 uid**:它现在只有 `conversation_id`;需先 `repo.get_conversation` 拿 `owner_uid`,再 `repo.get_user_profile(project_id, owner_uid)`,`enabled=False` 或无画像 → 传空串。`answer_once`(eval 用)默认**不注入**画像(评估要测 KB 本身,避免画像干扰基线)——或加开关单独测「带画像」增益。
- **篇幅护栏**:注入前对 profile 渲染文本截断(如 ≤ 500 字),防长画像挤占上下文。

### 15.6 提炼:cadence 门控 + LLM(辩证增量)

**新增 `app/services/profile/`**(独立包,与 glossary/eval 并列):

```python
# profiler.py
async def refine_user_profile(
    *, repo, llm_complete, llm_config, prompts,
    project_id: UUID, owner_uid: str,
    lookback_days: int, min_turns: int, min_support: int, max_terms: int,
) -> UserProfile | None:
    """读该 uid 近期对话(自 source_cursor 增量)+ 现有 profile → cadence 门控 →
    LLM 辩证提炼稳定画像 → upsert(尊重 locked_fields)。不到 min_turns 轮返回 None(跳过)。"""
```

- **cadence 门控**(护栏 + 省成本):自上次 `source_cursor` 以来新增对话轮数 `< min_turns` → 直接跳过(照抄 hermes「每 N 轮才评审」)。
- **辩证输入**:prompt 同时喂「现有 profile」+「近期问答摘要」,要求 LLM「用新证据**挑战**旧画像:稳定的保留,一次性的丢弃,矛盾的标 tentative」——不是每次全量重写,而是增量演化。
- **尊重用户编辑**:`locked_fields` 里的字段自动提炼**不覆盖**(用户纠偏优先);`updated_by="user"` 的字段除非用户解锁否则保留。
- **模型分层(可选,接 §7.2 待办)**:提炼可路由到廉价 `auxiliary` 模型 + 历史摘要压缩,控成本。

### 15.7 护栏(自动沉淀 → 靠「可见可纠偏 + 稳定性」兜底)

因为放弃了逐条 review,护栏改由下面几条共同承担:

1. **稳定性门控**:`min_support` 跨多轮复现才转正;单次/矛盾信号进 `tentative` 不注入(§15.3)。**这是「不固化临时性」的第一道闸**。
2. **cadence 门控**:`min_turns` 轮才提炼一次,滤抖动、省成本。
3. **用户可见可纠偏**(替代 review 的核心护栏):前端「我的画像」可查看/编辑/锁字段/整体关闭(`enabled`)。自动提炼永远让位于用户显式编辑。
4. **不凌驾 KB 铁律**:画像注入在「以 KB 为准、不编造」之后,只调风格口径,标注为「背景非事实」(§15.5)。
5. **隐私克制**:prompt 明禁提炼业务无关的个人隐私;`terms` 只收业务口径。
6. **可回滚**:`version` + revision 快照,画像跑偏可回退某版或清空。
7. **配置默认关**:`profile_enabled=false` + `interval_min=0`,先手动/dry-run 观察质量(阶段 A 影子模式),再开自动注入。
8. **默认不进 eval**:`answer_once` 不注入画像,保评估基线纯净。

### 15.8 组件与文件落点

| 文件 | 变更 | 阶段 |
|---|---|---|
| `app/domain/models.py` | 新增 `UserProfile`(+ 可选 `ProfileRevision`) | A |
| `app/infra/db/orm.py` + `base.py` | `ProfileORM` + `CREATE TABLE IF NOT EXISTS` / 幂等列迁移(仿 §8.4) | A |
| `app/domain/repository.py` + `app/infra/repo_sql.py` | `get_user_profile` / `upsert_user_profile` / (可选)`list_user_profiles` | A |
| `app/services/profile/__init__.py` / `profiler.py` | 新增包 + `refine_user_profile`(cadence 门控 + LLM 辩证提炼 + 尊重 locked) | A |
| `app/services/ingest/prompt_registry.py` | `chat/system` 加 `{user_profile}` 占位;新增 `profile/refine`(+`_user`)提炼 prompt(禁隐私、只沉淀稳定) | A |
| `app/services/chat.py` | `_system_prompt` 加 `user_profile` 参数;`chat_stream` 取 `owner_uid` → 读 profile → 注入 | B(注入)|
| `app/api/routes/profile.py`(新) | `POST /projects/{pid}/profile/refine?uid=`(手动触发,先于定时器验证)+ `GET /projects/{pid}/profile`(本人)+ `PATCH`(编辑/锁字段/开关) | A(refine)/ B(读写)|
| `app/services/profile/scheduler.py` | `ScheduledProfiler`——逐行仿 `ScheduledGlossaryMiner`(§8):`check_interval_s` 醒,遍历项目下活跃 uid,`_last` 节流,调 `refine_user_profile` | C |
| `app/main.py`(lifespan) | 仿 glossary/refiner 段构造并按开关启动 `ScheduledProfiler`,`app.state.profiler=...`,关闭 `stop()` | C |
| `app/config.py` | 加 `profile_*` 配置项(§15.9) | A(阈值)/ C(定时)|
| `frontend/src/{api,pages}` | 「我的画像」页/面板:查看 + 编辑 + 锁字段 + 开关;类型 + client | B |
| `tests/test_profile_profiler.py` / `..._scheduler.py` | 稳定性门控 / cadence / locked 不覆盖 / tentative 不注入 / 注入渲染 / 调度语义 | A/B/C |

### 15.9 配置项（`app/config.py`,仿 glossary/eval 命名)

| 键 | 默认 | 说明 |
|---|---|---|
| `profile_enabled` | `false` | 定时器总开关 |
| `profile_interval_min` | `0` | 定时间隔(0=只手动) |
| `profile_check_interval_s` | `300` | 定时器唤醒频率 |
| `profile_inject_enabled` | `false` | ⚠️ 岔口:是否真的把画像注入 system prompt(阶段 A 影子模式设 false,只提炼不注入) |
| `profile_lookback_days` | `30` | 提炼采样最近几天对话 |
| `profile_min_turns` | `10` | cadence:新增对话轮数达到才提炼(护栏) |
| `profile_min_support` | `2` | 信号跨几次对话复现才转正(稳定性护栏) |
| `profile_max_terms` | `20` | 个人 terms 上限(控篇幅) |
| `profile_max_chars` | `500` | 注入 system prompt 的画像文本上限 |

### 15.10 分阶段实施步骤

- **阶段 A(提炼 + 影子模式,先跑通质量)**:`UserProfile` 表 + 仓储 + `profiler.refine_user_profile` + 提炼 prompt + 手动触发路由 + 配置阈值。**`profile_inject_enabled=false`**——只提炼、存表、**不注入**。**验收**:对一个有多轮历史的 uid POST refine → 生成合理画像(稳定项进、一次性的丢)→ 人工核对质量;单次信号不被固化、locked 字段不被覆盖。
- **阶段 B(注入 + 用户可纠偏)**:`_system_prompt` 加 `user_profile` + `chat_stream` 取 uid 注入(受 `profile_inject_enabled` 门控)+ prompt 模板加 `{user_profile}` 段 + 前端「我的画像」查看/编辑/锁/开关 + `GET/PATCH` 路由。**验收**:开注入后,同一 uid 的回答体现其口径/风格;用户编辑/锁定后自动提炼不覆盖;关闭后回退到无画像行为。
- **阶段 C(自动化)**:`ScheduledProfiler` + main.py 接线 + 定时配置 +(可选)per-project 开关(仿 §8.4)。**验收**:开定时后周期性更新活跃 uid 画像,靠 cadence/稳定性门控不抖动、不刷屏。
- **阶段 D(度量,接 ②)**:对「带画像 vs 不带画像」跑同一批问题比答分/满意度;把提升写进 §6 进度日志。

### 15.11 度量

画像不像 glossary 有确定性的 recall 判据,度量偏「回答质量」:
- **A/B**:同一批代表性问题,`profile_inject_enabled` 开/关各跑一次(`answer_once` 加临时注入开关),用 eval 裁判分对比(接自进化点 ②/eval)。
- **稳定性自检**:统计画像字段的 churn(每次提炼改动比例)——健康画像应快速收敛、低 churn;高 churn 说明门控太松,调 `min_support`/`min_turns`。
- **用户纠偏率**:被用户编辑/锁定/关闭的比例——高纠偏率=提炼质量差的信号。

### 15.12 测试要点

- 单测 `refine_user_profile`:构造跨多轮复现的稳定信号(应进)vs 单次信号(应丢/进 tentative)vs 与旧画像矛盾(应保旧+标 tentative);`min_turns` 未达 → 返回 None;`locked_fields` 字段自动提炼不覆盖;`source_cursor` 增量幂等(同段对话不重复消费)。
- 单测注入:`_system_prompt` 带 profile → 渲染含「用户背景」段且在 KB 铁律之后;`enabled=False`/空画像 → 与今天完全一致;超 `profile_max_chars` 截断。
- 单测 `ScheduledProfiler`:`interval<=0` 不触发 / 到点提炼 / `_last` 节流 /(可选)per-project 跳过。
- 集成:多轮对话 uid → refine → 画像入表 → chat 注入后 system prompt 含其口径 → PATCH 锁定某字段 → 再 refine 不覆盖该字段。

---

## 16. 阶段 C 落地记录:ScheduledEvalFeedback 定时器（2026-07-08）

进化点 ①(eval→refine)阶段 C 已实现:**补上此前缺失的自动触发点**。此前 `propose_reviews` 只有手动路由 `POST /eval/runs/{id}/feedback` 一个触发口——eval 跑完不回调、无定时器、前端无按钮。本节加进程内定时器,自动消费最近一次 done 运行的失败信号产靶向 review。**仍只建 review、不直接改 KB**(同一条 `propose_reviews`,护栏不变)。

### 16.1 交付清单

| 文件 | 变更 |
|---|---|
| `app/services/eval/feedback_scheduler.py`(新) | `ScheduledEvalFeedback`——仿 `ScheduledGlossaryMiner`:每 `check_interval_s` 醒,`interval_min<=0` 关闭,`_last` 单调时间节流;**`_processed` 游标**记每项目已消费的最近 run_id → 只在有新 done 运行时才调 `propose_reviews`(没新评测不重复产)。游标在 propose 成功后才落(失败下轮重试)|
| `app/main.py`(lifespan) | 仿 evaluator/glossary 段构造 `ScheduledEvalFeedback`,`app.state.eval_feedback=...`;`eval_feedback_enabled + interval_min>0` 才 `start()`;关闭 `stop()` |
| `tests/test_eval_feedback_scheduler.py`(新) | 4 个调度语义单测:`interval<=0` 不触发 / 有新 done 运行才产 / `last_run` 游标不重复消费 / 无 done 运行 noop |

### 16.2 设计要点 / 与兄弟调度器的差异

- **事件驱动 vs 定时驱动**:glossary/refine 调度器按 cadence 主动跑活;feedback 是 eval 结果的**消费者**,应对「新 done 运行」反应而非固定节奏。故用 `_processed` 游标——同一运行只消费一次,靠新运行到来推进(`interval_min` 仅作最小间隔节流,与兄弟保持一致的形制)。
- **不新建 eval**:定时器只读最近 done 运行,不触发评测(评测由 `ScheduledEvaluator` 负责)。二者叠加即「定时评测 → 定时消费」的全自动链,但彼此解耦。
- **护栏不变**:定时器只是"自动按下手动按钮",底层仍是 `propose_reviews`——只建 review、去重/幂等/`max_reviews`/弱类跨轮门控全部继承。

### 16.3 开启方式(观察质量后再开)

```
EVAL_FEEDBACK_ENABLED=true
EVAL_FEEDBACK_INTERVAL_MIN=60          # 每小时检查一次有无新 done 运行
# 可选阈值:EVAL_FEEDBACK_WEAK_SCORE / WEAK_FOLDER_SCORE / MIN_RUNS / MAX_REVIEWS
```

启动日志 `scheduled-eval-feedback 已启动 (每 60 分钟一轮)`;每消费一轮 `scheduled-eval-feedback: 项目 X 运行 Y 产 N 条靶向 review`。

### 16.4 至此 ① 闭环全线打通

能产信号(eval)、能消费(feedback:缺页/弱答/弱类)、能自动消费(定时器)、能靶向反哺(建页 / 带 hint 的靶向 refine)、能量化(重跑 eval)。剩余增强见 §14.4(非建模页富化增强、弱类混类型分派)与进化点 ②(自动长评测集,把 before/after 度量自动写回)。

---

## 17. 阶段 A 落地记录:用户画像影子模式（2026-07-08）

进化点 ③(用户/团队画像)阶段 A(影子模式)已实现并通过测试。**只提炼、存表,不注入回答**(`profile_inject_enabled` 默认关)——先积累画像、人工核对质量,阶段 B 再接入 `_system_prompt()`。存储走**专用表 `UserProfile`**,护栏基调**自动沉淀 + 用户可见可纠偏**(§15.0 拍板)。

### 17.1 交付清单

| 文件 | 变更 |
|---|---|
| `app/domain/models.py` | 新增 `UserProfile`(role/domains/terms/style + tentative/enabled/locked_fields/version/source_cursor/updated_by)|
| `app/infra/db/orm.py` | 新增 `UserProfileORM`(表 `user_profiles`,`(project_id,owner_uid)` 唯一);新表由 `create_all` 建,无需 ALTER |
| `app/domain/repository.py` + `app/infra/repo_sql.py` | `get_user_profile` / `upsert_user_profile`(按键 upsert)/ `list_user_profiles` + `_profile_to_domain` |
| `app/services/profile/__init__.py` / `profiler.py` | 新增包 + `refine_user_profile`:cadence 门控 → LLM 辩证提炼 → 跨版本转正合并 → upsert;纯函数 `_parse_profile`/`_norm_domains`/`_norm_terms`/`_promote_domains`/`_promote_terms` |
| `app/services/ingest/prompt_registry.py` | 新增 category `profile`:`refine`(system,禁隐私/只沉淀稳定)+ `refine_user`(user 模板,占位 existing/conversations/min_support)|
| `app/config.py` | 加 `profile_*` 10 项(inject 默认关;定时项留阶段 C)|
| `app/api/routes/profile.py` + `app/main.py` | `POST /projects/{pid}/profile/refine?uid=`(手动触发)+ `GET /projects/{pid}/profile?uid=`(核对);注册路由 |
| `tests/test_profile_profiler.py` | 纯函数(解析/归一/转正)+ 集成(cadence 跳过 / 首现落 tentative / 复现转正 / 幂等 / locked 不覆盖 / LLM 失败不清空),14 个用例全绿 |

### 17.2 关键设计决策

- **稳定性=跨版本转正(硬护栏,代码保证)**:LLM 提出的 domain/term **首次出现只落 `tentative`、不进 active、不会注入**;下一轮再次出现才转正为 active;上轮 tentative 里本轮没复现的直接丢弃。这样「某次问过 X」绝不被固化成「永远关心 X」——不依赖 LLM 自觉,代码强制。`min_support` 作为软约束写进 prompt(团队级/多次复现)。
- **role/style 立即生效**:它们是 LLM 对整段历史的综述(天然多轮),直接取最新值(locked 时除外);domain/term 是逐条软信号,才走转正。
- **cadence 门控 + 幂等**:`source_cursor` 记上次消费到的最新消息时间;新增轮数 `< min_turns` 直接跳过(省成本、滤抖动);同批第二次跑 `new_count=0` → 天然幂等,不重复提炼。
- **失败不清空**:LLM 调用异常 / 输出解析不出 → 返回 None,旧画像原样保留(不会被空结果冲掉)。
- **尊重用户编辑**:`locked_fields` 里的字段自动提炼不覆盖(`enabled=False` 阶段 B 注入时门控)——「可见可纠偏」的代码支点。
- **不注入(影子模式)**:阶段 A 不动 `chat.py`/`_system_prompt`;`profile_inject_enabled` 配置已就位但阶段 A 不消费。评测 `answer_once` 也天然不注入,基线纯净。

### 17.3 手动验证路径

```
# 先积累该 uid 的多轮问答,然后:
POST /api/v1/projects/{pid}/profile/refine?uid=<owner_uid>  → {"updated": true/false, "profile": {...}}
GET  /api/v1/projects/{pid}/profile?uid=<owner_uid>         → 当前画像(核对质量)
# 观察:首轮 domains/terms 落 tentative;对同 uid 再积累新问答后重跑 → 复现项转正为 active
```

### 17.4 下一步(阶段 B / C)

- **阶段 B(注入 + 用户可纠偏)**:`_system_prompt` 加 `user_profile` 参数 + `chat_stream` 取 `owner_uid` 读画像并注入(受 `profile_inject_enabled` 门控,置于 KB 铁律之后、标注为「背景非事实」、`profile_max_chars` 截断);`chat/system` prompt 加 `{user_profile}` 段;前端「我的画像」查看/编辑/锁字段/开关 + `GET/PATCH` 路由。
- **阶段 C(自动化)**:`ScheduledProfiler`(仿 `ScheduledGlossaryMiner`)+ main.py 接线 + 定时配置 +(可选)per-project 开关。
- **阶段 D(度量,接 ②)**:带画像 vs 不带画像跑同批问题比答分。

---

## 18. 阶段 B(初步)落地记录:画像注入 + 用户可纠偏（2026-07-09）

进化点 ③ 阶段 B **初步**已实现:画像**真正注入问答链路**(受 `profile_inject_enabled` 门控,默认仍关),并加了**用户可纠偏 PATCH**。至此画像从"孤岛"变成"开关一开即影响回答"。**前端「我的画像」本轮未做**(后端 GET/PATCH 已就位,留待前端接)。

### 18.1 交付清单

| 文件 | 变更 |
|---|---|
| `app/services/profile/profiler.py` | 新增 `render_profile_block(profile, max_chars)`:只渲染 **active** 字段(role/domains/terms/style),**tentative 绝不注入**;`enabled=False`/空 → 空串;超 `max_chars` 截断 |
| `app/services/ingest/prompt_registry.py` | `_chat_system_default` 加 `{user_profile}` 段:**置于 KB 铁律之后**,标注「用户背景(仅供参考,非事实来源)…不得作为事实依据」;为空则整段不出现(行为同旧) |
| `app/services/chat.py` | `_system_prompt` 加 `user_profile` 参数;新增 `_profile_text`(按会话 `owner_uid` 取画像→渲染,受 `profile_inject_enabled` 门控、异常静默不阻断问答);`chat_stream` 组 system 时注入。**`answer_once`(eval)不走这里,基线保持纯净** |
| `app/api/routes/profile.py` | 新增 `PATCH /profile?uid=`:改 enabled/locked_fields/role/domains/terms/style,`updated_by='user'`、version+1;后续自动提炼尊重 locked |
| `tests/test_profile_inject.py`(新) | 渲染(active-only/禁用/截断)+ system prompt 注入(在铁律之后、空则无段)+ chat_stream 端到端(开关开=注入、关=不注入)+ PATCH 编辑/锁,8 用例;全量 265 passed |

### 18.2 关键设计决策

- **只注入 active、绝不注入 tentative**:阶段 A 的稳定性护栏(首现落候选、复现才转正)在注入这层继续生效——没转正的信号不会影响回答。
- **画像不凌驾 KB 铁律**:注入段在「仅依据知识库、不编造」之后,且明写「非事实来源,只调侧重/口径/表达」。防画像被当事实来源编造。
- **默认关 + 失败静默**:`profile_inject_enabled` 默认 false(阶段 B 也先影子);注入路径任何异常都吞掉回退空串,绝不阻断问答。
- **eval 不注入**:只有 `chat_stream` 注入;`answer_once` 不动,保评估基线纯净(§15.5)。
- **PATCH = 可纠偏护栏的落地**:用户改/锁字段后 `updated_by='user'`,`locked_fields` 让自动提炼绕开该字段(profiler 已实现 locked 不覆盖)。

### 18.3 开启方式 / 手动验证

```
PROFILE_INJECT_ENABLED=true         # 打开注入(默认关)
# 前提:该会话 owner_uid 已有画像(先跑 §17.3 的 refine)
# 之后对该 uid 的会话提问,system prompt 即带「用户背景」段;答案体现其口径/风格
PATCH /api/v1/projects/{pid}/profile?uid=<uid>  {"enabled":false}         # 用户关闭自己的画像
PATCH .../profile?uid=<uid>  {"role":"…","locked_fields":["role"]}       # 编辑并锁定,自动提炼不再覆盖
```

### 18.4 前端「我的画像」(2026-07-09,已做)

新增侧边栏「我的画像」页,查看/编辑/锁字段/开关一站式;后端 `uid` 改为**可选、缺省=当前登录人**(`principal.uid`),前端无需关心 uid(dev/moa 都对)。

| 文件 | 变更 |
|---|---|
| `app/api/routes/profile.py` | 三个路由 `uid` 改可选,缺省取 `get_principal().uid`——「我的画像」即当前登录人;显式传 uid 仍可查他人 |
| `frontend/src/api/types.ts` | 加 `UserProfile` / `ProfileTerm` / `ProfileRefineResult` |
| `frontend/src/api/client.ts` | 加 `getProfile` / `refineProfile` / `patchProfile`(均不传 uid=当前人) |
| `frontend/src/pages/MyProfile.tsx`(新) | 角色/领域(tags)/口径(term=含义 可增删)/风格 编辑 + 每字段🔒锁定 + 启用开关 + 「重新提炼」按钮 + 候选(tentative)只读展示 |
| `frontend/src/{App.tsx,components/Layout.tsx}` | 路由 `/profile` + 侧栏入口「我的画像」 |
| `tests/test_profile_inject.py` | 加"不传 uid→当前登录人"用例;`tsc --noEmit` 通过、后端 9 用例全绿 |

### 18.5 阶段 B 剩余

- **profiler 对 glossary 去重**(§15 追问点):个人 term 若已是团队 glossary 词条则丢弃,把"团队词→glossary、个人口径→profile"从 prompt 软约束变成代码硬保证。
- **`ProfileRevision` 版本快照**:当前只有 `version` 整数,尚不能按版回滚。

---

## 19. 阶段 C 落地记录:ScheduledProfiler 定时器（2026-07-09）

进化点 ③ 阶段 C 已实现:后台定时器周期性对各项目的**活跃用户**自动提炼画像,把此前只能手动 `POST /profile/refine` 的动作变成无人值守。**默认关**,开 `profile_enabled` + `profile_interval_min>0` 才周期跑。

### 19.1 交付清单

| 文件 | 变更 |
|---|---|
| `app/services/profile/scheduler.py`(新) | `ScheduledProfiler`——逐行仿 `ScheduledGlossaryMiner`:每 `check_interval_s` 醒一次,对每个项目按 `interval_min` 节流(`_last[pid]` 记单调时间),到点收集该项目**活跃 owner_uid**(有对话、非无主),逐个调 `refine_user_profile`;单用户失败不影响其余 |
| `app/main.py`(lifespan) | 仿 glossary 段构造并按开关启动 `ScheduledProfiler`,复用 `_llm_complete`/`config_from_settings()`/`PromptRegistry`;`app.state.profiler=...`;关闭时 `stop()` |
| `tests/test_profile_scheduler.py`(新) | 4 个调度语义单测:`interval<=0` 不触发 / 到点提炼活跃用户 / 同窗口节流(即使有新对话也不重复) / 无活跃用户项目跳过不报错 |

### 19.2 关键设计决策 / 与 ScheduledGlossaryMiner 的差异

- **per-项目节流 + per-用户提炼**:glossary 是"每项目挖一次";画像是"每项目下每个活跃用户各提炼一次"。节流仍按项目(`_last[pid]`),避免每次唤醒扫全部用户。
- **双重节流,不怕勤扫**:调度器按 `interval_min` 节流之外,`refine_user_profile` 内部还有 **cadence 门控**(新增对话轮数 < `min_turns` 直接返回 None)——即使天天扫,没聊新内容的用户也不会重复烧 LLM。
- **健壮**:`_loop` 吞异常只 log(照抄现有 scheduler);单个用户 refine 失败被 try/except 兜住,不影响同项目其他用户。
- **无新增配置**:阶段 A 已把 `profile_*`(enabled/interval_min/check_interval_s/lookback/min_turns/min_support/max_terms)配齐,阶段 C 直接消费。
- **未做 per-project 开关**:§15.8 里是"可选";本轮从简未加(glossary 有 `Project.glossary_mining` 那套)。若日后要按项目排除,可仿 §8.4 补 `Project.profile_enabled`。

### 19.3 开启方式

```
PROFILE_ENABLED=true
PROFILE_INTERVAL_MIN=1440      # 每天一轮
# 注入仍需单独开:PROFILE_INJECT_ENABLED=true(否则只提炼不影响回答)
```

启动日志 `scheduled-profile 已启动 (每 1440 分钟一轮)`;每轮 `scheduled-profile: 项目 X 提炼 N/M 个用户画像`。

### 19.4 至此 ③ 主线完成

能提炼(A 影子)、能注入回答(B,`profile_inject_enabled` 门控)、能用户自控(B 前端 + PATCH)、能自动提炼(C 定时器)。剩余为增强/护栏:profiler 对 glossary 去重、`ProfileRevision` 版本快照、阶段 D 度量(带/不带画像比答分,接进化点 ②)。
