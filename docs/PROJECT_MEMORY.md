# BI-WIKI 项目记忆

> 用途：在不同 Codex session 之间传递稳定的项目背景、判断和决策。
> 最近更新：2026-07-14（Asia/Shanghai）

## 项目定位

BI-WIKI 已经不只是一个 Wiki/RAG 项目。当前更准确的定位是：

**自进化 BI 语义层 + 可执行数据分析 Agent。**

现有主链路覆盖：数据源/文档采集、动态 ingest、Entity/Metric/Glossary 语义建模、
混合检索、图谱与血缘、问答、NL2SQL、只读 SQL 执行与纠错、Eval、Review、Refine、
用户画像和 OpenTelemetry 可观测。

## 2026-07-14 核心判断

项目横向功能已经很宽，当前主要矛盾不是缺少新模块，而是核心价值链尚未在真实数仓、
真实问题和真实用户中得到量化证明。继续铺新页面或新 Agent 概念的优先级低于把一条主链路跑透。

如果只能选择一个攻坚方向，优先做：

**真实数仓上的可度量 NL2SQL + 失败驱动的语义进化。**

## 推荐优先级

1. 建立 50～100 道真实 BI 问题的基准集，覆盖单表、指标、时间分区、多表 JOIN、
   同环比、维度拆解和“为什么下降”等场景。
2. 正式接通并验证 `mtbi-cli onesql` 协议。目前默认执行器对输出 JSON 的解析是按约定猜测，
   上真实数仓前必须核对。
3. 度量表召回率、schema 幻觉率、SQL 执行成功率、结果正确率、自纠错成功率、延迟、
   成本和人工采纳率。
4. 将 Agent 失败分类为 glossary/entity/metric/join/grain/filter 等 semantic gap，自动生成
   Review/Refine，更新后重跑原题并记录 before/after，形成可证明的自进化闭环。
5. 简单查数稳定后，再攻 M3 引导分析：指标依赖树、贡献度拆解、维度下钻和证据化解释。

## 已确认的技术决策

- **测试必须使用 PostgreSQL，不采用 SQLite 作为后端测试方案。** 后续测试隔离应通过专用
  PostgreSQL 测试库、明确的测试数据库配置和防误连保护实现；不能以切换 SQLite 来换取便捷性。
- PostgreSQL 是需要被测试覆盖的真实运行语义，包括时区、JSON、事务、并发、约束和 SQL 方言。

## 暂不优先

- 多 Agent 或为了概念完整而引入 Agent 框架。
- 在当前文本 ReAct 能完成任务时，单独追逐 native tool calling。
- 没有明确用户需求的数据源连接器扩张。
- 在核心价值未验证前进行会打断主线的全面架构重写。

## 已验证的工程现状

2026-07-14 已完成 PostgreSQL 测试基线治理：

- 前端 `npm run build` 通过；主 JS 包约 2.44 MB（gzip 约 786 KB），后续可路由级拆包。
- 真实 PostgreSQL 测试库下后端最新为 `314 passed`；Ruff 0 问题。
- 测试优先读取显式 `TEST_DATABASE_URL`，未配置时兼容性回退为运行库名加 `_test`。
- 测试执行任何 drop/create 前会硬校验：必须是 PostgreSQL、库名必须以 `_test` 结尾、
  测试 URL 不能等于运行 URL。
- SQLite 下曾出现的 naive/aware datetime 差异不作为修复目标；项目以 PostgreSQL 运行语义为准。
- 搜索自动权重已恢复体量信号，相关回归测试通过。
- OTel 与内容采集的代码默认值均改为关闭，避免默认采集 Prompt/响应内容。
- 已用真实 OneSQL 网关验证 `mtbi-cli onesql`：成功时 stdout 是 JSON 对象数组，stderr 输出
  `queryId`；失败时退出码为 1，stderr 同时包含 queryId 和 Presto 错误。
- `mtbi_cli_executor` 已按真实协议严格解析，保留 queryId，传递本地/远端超时，并在取消时
  回收 CLI 子进程；无法解析的输出会报错，不再伪装成成功结果。
- 改造后真实 `SELECT 1` 执行器探针通过。
- 已建立首个版本化基准集 `benchmarks/agent/bi_test_gameserver_login_v1.json`，包含 5 道
  `bi_test.gameserver_login_benchmark` 单表问题；配套准备脚本、运行器和确定性评分器。
- 5/5 道人工标准 SQL（gold SQL）结构基线通过；其中首题已跑通真实 OneSQL 并与预期结果
  精确一致：2024-06-10 的 DAU 为 39,696,221，登录次数为 175,112,326。
- 上述 gold 基线证明的是检索、语义接地、静态护栏、执行协议和结果比对链路，不代表 LLM 的
  NL2SQL 准确率。2026-07-14 直接交叉验证 AIMana CLI：`claude-opus-4-8` 流式请求会被
  Bedrock Anthropic 地区策略以 HTTP 400 拒绝，但同模型加 `--no-stream` 可成功；Qwen 流式也可成功。
  说明故障限于 AIMana 的 Claude 流式上游/出口路由，而非 CLI 登录态或全部模型不可用。恢复稳定
  模型路径后必须运行同一基准得到真实模型分数。
- 为保证显式英文表标识不被高权重噪声页面淹没，关键词召回与混合排序均加入长 ASCII 标识
  identity anchor，并有 PostgreSQL 回归测试覆盖。
- 两个 ClickHouse 辅助脚本已移除源码中的默认密码，现要求显式提供 `CH_PASSWORD`。
- 现有问答评估模块已原生支持每题选择 `chat`、`agent_chain` 或 `agent_loop`。Chain 题走固定
  NL2SQL，Loop 题走与分析页相同的 ReAct 循环及自纠错；两种 Agent 题均可选只读执行（默认
  关闭且仍受部署总闸、最大步数和最大 SQL 次数保护）。候选表复用现有召回率，改写词、表、
  SQL、循环步骤、校验、Query ID 和执行结果写入同一 `EvalResult.details` 并在 Eval 页面展示。
- Eval 的「从对话导入」会先要求选择整批题目的评测目标（普通问答 / Agent Chain / Agent
  Loop）；Agent 类型还可选择是否允许只读执行。后端持久化批次选择，并对普通问答强制关闭
  Agent 执行，避免导入后逐题改类型或误开执行。
- 三类 Eval 已使用不同能力标准，而非只切换执行器后共用一个分数：Chat 评回答质量与知识页
  召回；Chain 确定性检查接地、SQL 生成/校验、目标表、必需/禁止 SQL 词、执行和结果匹配；
  Loop 在结果能力上增加 finalize、步数预算、预期动作及失败后自纠错。题目标准存
  `EvalItem.criteria`，逐题能力检查存 `EvalResult.metrics`，运行按 target 聚合到
  `EvalRun.capability_scores`。
- 不同 target 的分数含义不同，前端趋势和运行记录按 `chat/agent_chain/agent_loop` 分别展示
  通过率，禁止混成“总均分”。旧 `avg_score/folder_scores/recall_rate` 仅继续承载 Chat 裁判与
  Chat Feedback 兼容信号，Agent 不混入弱类均分。
- 评测架构决策：第三方负责最终能力评估；项目内部以现有 PostgreSQL Eval 模块承担日常回归、
  历史趋势和 failure→Review/Refine。独立 JSON benchmark 不再扩建为第二套平台，只保留为临时
  开发调试/确定性链路探针，后续题目优先录入 Eval 的 Agent Chain 类型。
- 本阶段完成后 PostgreSQL 全量 `314 passed`，Ruff、shell 语法与前端生产构建通过。
- 本地 `.env` 第 12～20 行存在 python-dotenv 解析警告；未读取或记录其中内容，后续应由维护者
  检查其格式。HF Hub 未配置 token 的警告不影响本地向量模型加载。

这些是当时工作树上的快照，不应永久视为事实；后续 session 应重新运行测试和静态检查确认。

## 建议近期路线

- 第 1 周（已完成首个纵切）：PostgreSQL 测试隔离、真实 SQL 网关和首批 5 题基准已落地。
- 下一步：先恢复一个可用的模型 provider，在同一版本化基准上测真实 NL2SQL；随后扩充到
  20～30 题，集中修复表召回、SQL 方言、分区和 JOIN 失败，并增加执行审计与回放。
- 第 3 周：打通 failure → semantic gap → Review/Refine → 重跑评测。
- 第 4 周：选择一个核心指标完成端到端引导分析，并让 3～5 名真实用户盲测。

最终希望形成的项目证据是：在 N 道真实 BI 问题上，执行成功率、结果正确率、语义补全后的
失败修复率和人工查数耗时均有可量化改善。

## 协作约束

- 当前工作树存在用户尚未提交的 BI Agent 相关改动；不要覆盖、回滚或顺手整理这些改动。
- 默认先做只读分析；只有用户明确要求实现时才改业务代码。
- 每次形成稳定决策、优先级变化或经过验证的重要发现时，更新本文；不要记录密钥、隐私数据、
  临时日志或未经验证的猜测。
