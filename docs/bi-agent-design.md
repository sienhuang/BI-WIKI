# BI 分析 Agent — 设计文档

> 状态:M0(SQL 建议)+ M1(只读执行,前端「自动执行」开关 + 后端总闸 + 静态校验多重闸)+ M2(ReAct 循环:run_sql 工具 + 报错自纠错重试 + max_sql_runs 护栏)已落地。`mtbi_cli_executor` 已按真实 OneSQL 成功/失败协议完成核对与改造；M3 引导分析待做。在 BI-WIKI 现有的 RAG 服务 + 语义层 + 自进化之上,**加一层编排,变成能自主查数、写 SQL、执行、解释的数据分析 agent**。
> 核心判断:**agent 需要的手脚(知识、语义层、词表、执行后端、记忆、可观测)大部分已具备,真正要新建的只有两块——编排循环 + 接地在语义层上的 NL2SQL。**
> 本文档随实施推进更新,末尾「进度日志」记录每一步。

---

## 0. 定位:从"无状态函数"到"带工具的循环"

现状 BI-WIKI 里 LLM 是**无状态函数**:给输入(问题/上下文)→出输出(答案/评分/结构化),一次调用结束。
agent = **LLM 在循环里带工具自主决策**:拿到分析问题 → 自己规划该查什么、定哪张表/什么口径 → 生成 SQL → 执行 → 看结果不对就改再试 → 给出带真实数字与 SQL 的回答。

一句话目标:**用户问「上周 MLBB 付费为什么掉」,agent 自己接地(找表/口径)→ 写 SQL → 跑数 → 归因解释**,而不是只答"知识库里写了什么"。

> 结构性提醒(承 self-evolution-design.md §1):BI-WIKI 主体是 RAG **服务**;agent 是**加在其上的一层编排**,不是把整个服务改成 agent。服务层继续保证"接地、不编造",agent 层负责"多步、用工具、迭代"。

---

## 1. Agent 循环(plan → tool → observe → iterate)

```
用户分析问题
   │
   ▼
┌───────────────── Agent 编排循环(LLM + 工具,带预算/步数上限)──────────────┐
│  ① 规划:要回答这个问题,需要哪些表/指标/口径?先查什么?                    │
│  ② 接地:resolve_terms(业务名→库表) + search_kb(找相关 entity/metric 页)   │
│         + get_semantics(取目标表的 grain/列角色/join/口径)                  │
│  ③ 生成:NL2SQL —— 基于②的语义上下文写 SQL(只用语义层里存在的表/列)       │
│  ④ 校验:SQL 静态检查(只读?只引用已知表列?带 LIMIT?)——不过则回③改      │
│  ⑤ 执行:run_sql(只读 + LIMIT + 超时 + 成本预算)                           │
│  ⑥ 观察:成功→⑦;报错/空结果→带错误信息回③修正(重试上限 N 次)             │
│  ⑦ 解释:基于**真实返回的数字**归因/回答;附上所用 SQL 与口径说明            │
└──────────────────────────────────────────────────────────────────────────┘
   │
   ▼
回答(结论 + 数字 + SQL + 口径/假设 + 可选下钻建议)
```

护栏贯穿全程:步数/token/成本预算上限、只读、schema 校验、结果接地(见 §5)。

---

## 2. 工具清单:大部分复用现有,只两块新建

| Agent 需要的工具 | BI-WIKI 现状 | 动作 |
|---|---|---|
| `search_kb(query)` 检索知识页 | ✅ `retrieve_context` / `hybrid_search` | 包成 tool |
| `resolve_terms(nl)` 业务名→库表 | ✅ glossary + `rewrite_query` | 包成 tool |
| `get_entity_semantics(table)` 粒度/列角色/join/口径 | 🟡 entity 页 `frontmatter.semantic_model`(`run_modeling` 在写) | 包成 tool;缺的靠自进化补 |
| `get_metric(metric)` 指标口径/表达式 | 🟡 metric 建模(`run_metric_modeling`) | 包成 tool |
| `generate_sql(question, ctx)` **NL2SQL** | ❌ | **新建(核心)** |
| `validate_sql(sql)` 静态校验 | ❌ | **新建(护栏)** |
| `run_sql(sql)` 执行 | ✅ **OneSQL 网关**(`mtbi-cli onesql <sql> --engine PRESTO/SPARK/DORIS`) | 包成 tool + 加只读/限额 |
| `interpret(results)` 解释结果 | ✅ LLM 现成 | prompt |
| 编排循环(plan/observe/iterate) | ❌ | **新建(核心)** |
| Agent 记忆(角色/口径偏好) | ✅ 用户画像(自进化③) | 注入 agent 上下文 |
| 多步 trace 可观测 | ✅ OTel(已接)| agent 每步一个 span |

**真正新增的只有两块**:**① 编排循环**;**② 接地 NL2SQL(+ 校验)**。其余都是"把已有服务包成工具"。

> 执行后端已就绪(OneSQL)是这条路能走通的关键前提——很多 NL2SQL 项目卡在没有可执行的数仓,BI-WIKI 有。

---

## 3. 只需新建的第一块:编排循环

**先厘清两个概念(别混为一谈)**:
- **ReAct** 是**控制流模式**(reason→act→observe 循环),回答"怎么一步步推进";
- **tool-use / function calling** 是**动作的表达机制**(模型吐结构化 JSON 调用,而非文本让你正则解析)。

二者不是二选一——**最终都是一个 ReAct 形状的循环,区别只在"动作"是结构化 tool-use 还是文本解析**。native tool-use 就是"更可靠地实现同一个 ReAct 循环"(schema 校验、参数干净、Claude 专门训练过);文本式 ReAct 的唯一硬优势是"不挑模型"。

**结论一:什么时候才需要"循环"**
- **M0 / M1 不需要 agent 循环**:它们是**固定链路**(`resolve_terms → search_kb → get_semantics → nl2sql → validate [→ execute → interpret]`),一条直线走完,没有 LLM 自主决定下一步——用普通函数编排即可,最简单最可控。
- **只有 M2**(报错反思重试、多表规划、反问澄清)才真正需要"LLM 驱动的循环",那时才引入 tool-use。**别一上来就套 agent 框架。**

**结论二:动作机制做成可替换的适配层**
- **主用 native tool-use**(可靠、护栏契合:执行前直接校验 JSON 参数,对"跑 SQL 前先 validate"是刚需);循环形状仍是 ReAct。
- 编排层把"动作机制"抽象成适配器:**provider 支持 function calling 就走结构化 tool_calls,不支持就退化到文本 ReAct 解析**。对冲多 provider 的可移植性风险,契合现有 LLM 抽象(openai-compat / cli 两条路)。
- ⚠️ **前置必查**:agent 实际跑的模型(qwen 端点 / CLI)到底支不支持 function calling?支持→native tool-use;不支持→要么把 agent 单独路由到支持的模型(如 Claude),要么文本 ReAct 兜底。见 §9。

**循环的硬约束(M2 引入)**
- **硬上限(护栏)**:单次会话 `max_steps`(如 6)、`max_sql_runs`(如 3)、token/成本预算——用尽即停,给出"目前拿到的最好答案 + 未完成说明"。
- **状态**:每步的工具调用与观察结果进 agent 的短期上下文(scratchpad);跨请求的稳定偏好走用户画像(不混)。
- **可观测**:每步(plan/tool/sql/observe)一个 OTel span,挂在请求 trace 下——agent 跑歪了,Jaeger 上一眼看出卡在哪步。

---

## 4. + 第二块:接地 NL2SQL(靠语义层防幻觉)

NL2SQL 最大的坑是**幻觉 schema**(编不存在的表/列/join)。BI-WIKI 的 entity/metric 语义层就是解药:

- 生成前,先用 `resolve_terms` + `search_kb` 圈定**候选表**,取它们的 `semantic_model`(grain、列角色、别名、取值域、join 键、time_column、示例 SQL)作为 SQL 生成的**接地上下文**。
- prompt 明确:**只能用给定语义上下文里出现的表和列**,口径按 `metrics`/`note`,时间过滤用 `time_column`/`required_filters`。
- 语义层给得越全,SQL 越准 → 这直接把"把 entity/metric 语义模型做厚"变成 agent 的前置收益(见 §7 飞轮)。

---

## 5. 护栏:执行 SQL 的 agent 是另一个风险量级

答知识库最多答错话;**执行 SQL 会跑错数、烧算力、误导决策**。上线前这些是硬红线:

1. **只读**:SQL 静态校验拒绝 DDL/DML(只允许 SELECT/WITH);经只读账号/引擎执行。
2. **schema 白名单**:SQL 引用的表/列**必须在语义层里存在**,`validate_sql` 校验不过就打回重写——这是"防幻觉 schema"的硬闸。
3. **限额**:强制注入 `LIMIT`、设查询超时、行数/扫描量/成本预算;超限中止。
4. **结果接地**:回答**只能基于真实返回的数字**,prompt 禁止 LLM 自行编造数值;答案须附上所用 SQL,便于核对。
5. **人工确认门**:贵的/越界的查询先给人确认(复用 review 工作流的思路);先在**沙箱/受限库**上线。
6. **可回溯**:每次执行的 SQL + 结果 + 归因落库(既是审计,也是自进化的语料)。

---

## 6. 与自进化形成飞轮(不是两套东西)

agent 和已有的自进化闭环互相喂:

- agent 生成的 SQL **报错 / 找不到表 / 答"不知道"** = 直接的**缺页/弱语义信号** → 喂进**已有的 eval→refine 闭环(自进化①)** → 补 entity/metric 语义模型 → 下次 SQL 更准。
- agent 反复问到、但词表没覆盖的业务名 → **glossary 挖掘(自进化④)** 的高质量信号源。
- **用户画像(自进化③)= agent 的记忆**:理解歧义("他说的大盘=不含新增的 DAU")、决定回答风格。
- agent 跑出的"好问答"(SQL 正确 + 结果被采纳)→ 沉淀成**回归评测题(自进化②)**,防 NL2SQL 回归。

**结论:agent 不是另起炉灶,而是站在自进化打磨出的地基上;它跑出来的失败与成功,又反哺自进化把地基夯得更实。**

---

## 7. 里程碑(crawl → walk → run)

- **M0 · SQL 建议(不执行)** — **固定链路,无 agent 循环**:问题 → 接地(resolve_terms + search_kb + get_semantics)→ 产出**候选 SQL + 口径解释**,**不执行**,人去跑。零执行风险、立刻可用、把最难的"接地 NL2SQL + 校验"先练出来。几乎全复用现有件。
  - 验收:对若干真实问题,产出的 SQL 只引用语义层里存在的表/列(校验通过率),人工判可用率。
- **M1 · 只读执行(单发)** — **仍是固定链路,无循环**:接 OneSQL 为工具,SQL→`validate_sql`→只读执行(LIMIT/超时/预算)→解释结果。无重试。
  - 验收:能对简单问题端到端出数;越权/写操作/引用未知表被拦。
- **M2 · Agent 循环** — **此处才引入 tool-use 驱动的循环**:加反思重试(报错/空结果→改 SQL)、多表规划、必要时反问澄清;步数/成本上限。**到这才算真正的 agent。**
  - 验收:能处理需要 join/多步的问题;失败能自我修正 N 次内收敛;超预算安全中止。
- **M3 · 引导分析**:主动追问、下钻、用指标语义做归因("为什么掉"→拆维度)。对齐 metric-semantic-model 的"引导分析"方向。

---

## 8. 组件与文件落点(建议,待细化)

- **新增包 `app/services/agent/`**:
  - `tools.py`:把现有能力包成统一 tool 接口(search_kb / resolve_terms / get_semantics / get_metric / run_sql),签名 + JSON schema 供 tool-use。
  - `nl2sql.py`:接地 SQL 生成 + `validate_sql`(只读 + schema 白名单 + LIMIT 注入)。
  - `orchestrator.py`:plan→act→observe 循环,预算/步数上限,每步 OTel span。
  - `sql_gateway.py`:OneSQL 执行封装(只读账号、超时、行数/成本限额、结果规整)。
- **prompt(PromptRegistry,category="agent")**:`plan` / `nl2sql` / `interpret` 等。
- **配置 `app/config.py`**:`agent_*`(enabled、max_steps、max_sql_runs、sql_row_limit、sql_timeout_s、cost_budget、sandbox_only 等;默认关/最保守)。
- **路由 `app/api/routes/agent.py`**:`POST /projects/{pid}/agent/ask`(M0 返回 SQL 建议;M1+ 返回执行结果),流式给中间步骤便于前端展示"agent 在想什么"。
- **前端**:一个"分析"页,展示 agent 的步骤(接地→SQL→执行→解释),SQL 可编辑重跑。
- **护栏复用**:人工确认门复用 review;执行审计落库(新表或复用 Job)。

---

## 9. 开放问题(实施前要定)

- **agent 模型支不支持 function calling(前置必查)**:agent 实际跑的模型(qwen 端点 / CLI provider)是否支持 OpenAI `tools`/`tool_calls`?支持→native tool-use;不支持→单独路由到支持的模型(如 Claude)或文本 ReAct 兜底。**这条不定,M2 循环的动作机制就没法定**(M0/M1 是固定链路,不受影响,可先做)。
- **动作机制适配层**:编排层把 tool-use / 文本 ReAct 抽象成可替换适配器(见 §3 结论二),而非写死一种。
- **OneSQL 接入方式**:走 `mtbi-cli onesql` 子进程(仿现有 CLI provider),还是有 HTTP 网关?只读账号/引擎怎么隔离?
- **schema 白名单来源**:直接读 entity 页的 `semantic_model`,还是单独物化一份"可查表/列清单"给 `validate_sql`?
- **默认引擎**:交互式默认 Presto;大数据量何时切 Spark(agent 自己判断还是固定策略)?
- **沙箱**:M1 先在哪个受限库/数据集上放开执行?

---

## 10. 进度日志

| 日期 | 里程碑 | 操作 | 状态 | 备注 |
|---|---|---|---|---|
| 2026-07-10 | — | 产出本设计文档(定位/工具清单/编排/NL2SQL接地/护栏/飞轮/M0-M3) | ✅ 方案完成 | 由"给 BI-WIKI 加 agent"讨论沉淀;下一步按 M0 落地 |
| 2026-07-10 | — | 精化 §3/§7/§9:ReAct(控制流)vs tool-use(动作机制)厘清;M0/M1 固定链路、M2 才上循环;动作机制做成可替换适配层;补"模型是否支持 function calling"前置必查 | ✅ 方案完成 | tool-use vs ReAct 讨论沉淀 |
| 2026-07-10 | M0 | 实现 SQL 建议(固定链路,不执行) | ✅ 完成 | `app/services/agent/`(tools 接地 + nl2sql 生成/校验 + orchestrator)+ prompt(agent/nl2sql)+ 配置 agent_* + `POST /agent/ask`;validate_sql 静态防幻觉(只读/表白名单/LIMIT);9 个新单测全绿,279 passed |
| 2026-07-10 | M0 | 前端「分析」页 | ✅ 完成 | `frontend/src/pages/Analyze.tsx` + 路由/侧栏「分析」+ types/client `agentAsk`;展示 改写词→接地表→SQL(可复制)→校验状态→解释;tsc 通过 |
| 2026-07-10 | M0 | agent 可观测:`@traced` 装饰器 + orchestrator 日志 | ✅ 完成 | 新增 `app/infra/otel.traced` 装饰器(免到处写 `with start_as_current_span`,自动嵌套、otel 关则 no-op);agent 各 step 贴 `@traced()` 即出 span(llm.generate 挂 generate 下);info 日志行带 trace_id;验证父子嵌套正确 |
| 2026-07-13 | M2 | 文本式 ReAct 循环(后端) | ✅ 完成 | `app/services/agent/loop.py`:因当前 LLM 端点不保证 native tool-use,走**文本协议**——每轮 LLM 出一个 JSON 动作(search_tables/get_table_semantics/validate_sql/finalize),执行工具后把 `Observation:` 喂回;`max_steps` 护栏;终校验白名单=agent 实际看过语义的表;prompt 新增 `agent/react`;路由 `mode=agent` 分派到循环。5 个循环单测(搜索→看语义→finalize、未看表即 finalize 标未知、validate 自我纠错、达步数上限、解析失败恢复)全绿 |
| 2026-07-13 | M2 | 「分析」页接上 agent 模式 | ✅ 完成 | `Analyze.tsx` 加「固定链路 / Agent 循环」Segmented 开关;agent 模式渲染 ReAct **推理步骤轨迹**(每步 图标+动作+思考+入参+观察);`types.ts` 补 `mode`/`steps`/`AgentStep`(此前后端已返回但前端类型缺);`client.ts` `agentAsk` 传 `mode`;未接地时 agent 模式也展示步骤便于排查;tsc + vite build 通过 |
| 2026-07-13 | M1 | 只读执行网关 + 护栏(后端) | ✅ 完成 | `app/services/agent/sql_gateway.py`:executor **可注入**(默认 `mtbi_cli_executor` 子进程调 `mtbi-cli onesql`,单测传 fake 不碰真实数仓);`execute_sql` 焊死五道护栏——总开关 `agent_execute_enabled`(**默认关**)→ validate 不过拒绝(复用 M0 白名单)→ 无 LIMIT 强制注入 → asyncio 超时兜底 → 行数截断;config 加 `agent_execute_enabled/sql_timeout_s/sql_engine`;8 个护栏单测全绿 |
| 2026-07-13 | M1 | 执行接进固定链路 + 结果解释 | ✅ 完成 | `suggest_sql` 加可选 `executor`:校验通过且开执行 → `execute_sql` 跑数 → `interpret_result` **基于真实返回数字**作答(prompt 禁编造/数据没有就说未覆盖);`SqlSuggestion` 加 `execution`/`answer`;prompt 加 `agent/interpret`;路由 chain 模式注入 `mtbi_cli_executor`(M2 循环执行留后续);2 个集成单测(不传 executor 保持 M0 / 开关+fake executor 出 answer)绿 |
| 2026-07-13 | M1 | 「分析」页展示执行结果 | ✅ 完成 | `Analyze.tsx` 加「回答」卡(高亮结论)+ `ExecutionView`(antd Table 结果 + 引擎/耗时/截断提示;未开执行显 info、真报错显 error);`types.ts` 加 `ExecutionResult` + `SqlSuggestion.execution/answer`;vite build 通过。⚠️ `mtbi_cli_executor` 的输出解析是**按约定 JSON 猜测**,接真实数仓前需核对 `mtbi-cli` 实际输出格式 |
| 2026-07-13 | M1+ | NL2SQL 接引擎方言(修 Presto 语法) | ✅ 完成 | 实测生成的 `DATE_SUB(CURRENT_DATE,7)` 是 Spark/MySQL 味、Presto 不认。根因:生成 prompt 没告诉 LLM 目标引擎。加 `_DIALECT_HINTS`(Presto/Spark/Doris 各一份日期函数小抄,Presto 明确禁 `DATE_SUB`/`DATEDIFF`、给字符串分区列比较写法),`agent_sql_engine` 现同时流进 `generate_sql` 与 react prompt |
| 2026-07-13 | M2 | 循环执行:run_sql 工具 + 自纠错 + 护栏 | ✅ 完成 | agent 循环真正会执行了。前端加「自动执行」Switch(逐次请求控制,`AskRequest.execute`);后端 `agent_execute_enabled` 保留为**部署级总闸**(按钮+总闸同真才跑)。loop 加 `run_sql` 工具:execute_sql 真跑→列名+样本行回喂;**报错回喂→agent 改 SQL 重试**(自纠错);`max_sql_runs` 护栏(默认 3);finalize 后基于成功执行 `interpret_result` 出 answer。react prompt 按 execute 条件性列 run_sql。chain 与 loop 统一由「按钮传不传 executor」控制。4 个 run_sql 循环单测(成功解释/报错自纠错/超预算被拒/执行关时拒绝)+ 全套 28 agent 测试绿;tsc+build 通过 |
| 2026-07-14 | M1 | 核对真实 OneSQL CLI 协议并改造执行器 | ✅ 完成 | 用无表访问的 `SELECT 1` 和无效 `SELECT` 分别验证成功/失败协议：stdout 为 JSON 对象数组，stderr 携带 `queryId` 与错误，结果值可能为字符串。执行器改为严格解析对象数组、结构化保留 queryId、传递本地/远端超时、取消时回收子进程；未知输出不再伪装为成功结果。前端展示 queryId 摘要；真实执行器探针通过，PostgreSQL 全量 `304 passed`、Ruff/前端 build 通过。 |
| 2026-07-14 | Eval | 建立首个真实 BI Agent 版本化基准并跑通 gold E2E | ✅ 基线完成 / 模型待恢复 | 新增 `bi_test_gameserver_login_v1` 5 题、准备/运行脚本与确定性评分器；修复显式英文表标识在关键词/混合排序中被权重淹没的问题。5/5 gold SQL 结构检查通过，首题经真实 OneSQL 执行并与精确预期结果一致。注意：gold 只验证接地→校验→执行→比对链路，不是模型准确率；当前 AIMana/Bedrock 因区域配置 HTTP 400 且无可用模型，恢复 provider 后需重跑真实 NL2SQL。全量 PostgreSQL `309 passed`、Ruff/前端 build 通过。 |
| 2026-07-14 | Eval | 现有问答评估原生支持 `agent_chain/agent_loop` | ✅ 完成 | `EvalItem` 可选 `chat/agent_chain/agent_loop` 和默认关闭的只读执行；Chain 走固定 NL2SQL，Loop 复用分析页 ReAct、自纠错、最大步数与最大 SQL 次数护栏。候选表接入原召回率，改写词、SQL、循环步骤、校验、执行详情落入同一 PostgreSQL `EvalResult`。前端现有「问答评估」页可配置目标并查看 Agent 详情。第三方负责最终能力评测，内部 Eval 负责回归/定位/Review-Refine；独立 JSON benchmark 不再扩建第二套平台。PostgreSQL 全量 `312 passed`、Ruff/前端 build 通过。 |
| 2026-07-14 | Eval | 对话批量导入先选择评测目标 | ✅ 完成 | 「从对话导入」弹窗可选择普通问答、Agent Chain 或 Agent Loop；Agent 批次可选只读执行，普通问答由后端强制关闭执行。解决整批默认导入为 chat 后需要逐题修改的问题。PostgreSQL 全量 `313 passed`、Ruff/前端 build 通过。 |
| 2026-07-14 | Eval | 按 target 拆分评测标准与能力聚合 | ✅ 完成 | Chat 继续评回答质量/知识召回；Chain 确定性评选表、SQL 接地/校验、执行和结果；Loop 额外评动作、收敛、预算和自纠错。新增 `criteria/metrics/capability_scores` JSON 扩展点；前端按类型动态配置标准、逐项展示检查并分别绘制通过率，禁止把不同口径混成总均分。旧 avg/folder/recall 聚合只保留 Chat 兼容信号。PostgreSQL 全量 `314 passed`、Ruff/前端 build 通过。 |
| 2026-07-16 | Skill v1 | 接入首个运行时分析 Skill | ✅ 第一阶段完成 | 新增 Skill 契约、内置注册表和确定性路由；首个 `login_activity_analysis` v1 固化登录活跃分析方法但不写死 schema。Loop 支持 auto/none/显式选择，将 Skill 方法注入 Prompt、限制动作并记录 id/version；分析页可选/展示，Eval 支持运行 Skill 与 `skill_match`。当前代码内置，效果验证后再做数据库版本化与管理平台。PostgreSQL 全量 `317 passed`、Ruff/前端 build 通过。 |
