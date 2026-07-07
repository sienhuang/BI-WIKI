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
| | ④ | 阶段 B 实现（ScheduledGlossaryMiner 定时器） | ⬜ 待办 | |
| | ④ | 阶段 C（建词条前后效果度量） | ⬜ 待办 | 接自进化点 ② |
| | ① | eval→refine 闭环方案设计 | ⬜ 待办 | |
| | ③ | 用户画像方案设计 | ⬜ 待办 | |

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
**下一步可选**：把代号清单喂进 miner 的 LLM 结构化步骤，让自动候选**直接自带 expansions**，免去事后 enrich。
