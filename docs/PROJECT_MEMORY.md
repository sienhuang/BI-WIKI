# BI-WIKI 项目记忆

> 用途：在不同 Codex session 之间传递稳定的项目背景、判断和决策。
> 最近更新：2026-07-16（Asia/Shanghai）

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
- 真实 PostgreSQL 测试库下后端最新为 `317 passed`；Ruff 0 问题。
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
- 已完成首个 BI Agent 运行时 Skill 纵切（不是 Codex `SKILL.md`）：定义 Skill 契约/注册表，
  内置 `login_activity_analysis` v1。Loop 支持 `auto/none/显式 id` 选择；Skill 方法注入系统
  Prompt，动作受 Skill 白名单约束，结果结构化记录 Skill id/version。分析页可选择并展示 Skill；
  Eval 可配置运行 Skill、期望 Skill，并以 `skill_match` 确定性检查路由结果。
- Loop 结果始终返回 Skill 路由状态，明确区分 `auto_matched`（自动命中）、`explicit`（显式
  选择）、`disabled`（手动禁用）和 `no_match`（自动未命中并退化通用 Loop）；分析页即使未
  接地或未产出 SQL 也会显示该状态，避免用户无法判断本次是否真正加载 Skill。
- `login_activity_analysis` 规定登录活跃分析方法（时间/分区、角色唯一键、DAU 与登录次数区分、
  区服拆解、空结果排查、证据化输出），不写死项目表/字段/指标口径，口径仍必须来自语义层。
- Skill 第一阶段为代码内置且使用确定性触发词路由，无额外 LLM 路由成本。验证有效后再做数据库
  版本化、项目覆盖、启停/审批和管理页面；不要在效果尚未验证时扩成大量 Skill。
- 评测架构决策：第三方负责最终能力评估；项目内部以现有 PostgreSQL Eval 模块承担日常回归、
  历史趋势和 failure→Review/Refine。独立 JSON benchmark 不再扩建为第二套平台，只保留为临时
  开发调试/确定性链路探针，后续题目优先录入 Eval 的 Agent Chain 类型。
- 本阶段完成后 PostgreSQL 全量 `317 passed`，Ruff、shell 语法与前端生产构建通过。
- 本地 `.env` 第 12～20 行存在 python-dotenv 解析警告；未读取或记录其中内容，后续应由维护者
  检查其格式。HF Hub 未配置 token 的警告不影响本地向量模型加载。
- 2026-07-16 已新增 `video/` Remotion 项目介绍视频：63 秒、1920×1080、30fps，覆盖语义生产线、
  混合检索/图谱、Agent Loop + Skill、真实 OneSQL 指标、Eval→Review→Refine 飞轮和执行护栏。
  可编辑源代码位于 `video/src/`，成片与封面位于 `video/out/`。视频后续改为 60fps 半帧插值，
  降低弹跳和旋转幅度；音频改为 Flo 普通话单条连续旁白，并移除低频背景声，避免机械、压迫和
  分段启停感。TypeScript 检查、关键帧视觉验收和 H.264 MP4 全量渲染均已通过。
- 2026-07-17 另生成 Qwen3-TTS VoiceDesign 中文旁白的独立候选版本：单条音轨实测 72.32 秒，
  镜头按相同比例延展至约 73 秒，成片为 `video/out/bi-wiki-qwen3-v1.mp4`。该版本不覆盖 Flo
  版，待人工试听后决定采用哪一版；默认 Remotion `npm run render` 现导出 Qwen 版。
- Qwen v1 的等比延展会令前几页在对应旁白结束前提前切换。2026-07-17 已根据音轨检测到的句末
  停顿重定时八个分镜并全量导出 `video/out/bi-wiki-qwen3-v2-synced.mp4`；默认 `npm run render`
  已改为此同步版本。
- 2026-07-17 用户指出 Qwen v2 的静音检测对齐仍不满足“旁白与页面/字体直接对应”。因此放弃旧分镜
  的修补，重建为 7 页、约 53 秒的 BI-WIKI 主链路视频：每页使用独立 Qwen3-TTS 音频，实测音频帧数
  直接作为该页的 Remotion duration，消除跨页旁白漂移。成片为
  `video/out/bi-wiki-rebuilt-qwen3.mp4`，生成脚本为 `video/scripts/generate_qwen_rebuild.py`；默认
  `npm run render` 已指向重建版。TypeScript、H.264 全量渲染和 SQL 护栏页关键帧视觉抽检通过。
- 重建版虽同步正确，但用户认为内容密度不及原 `bi-wiki-overview-with-audio.mp4`。因此 2026-07-17
  恢复原八段丰富视觉（语义生产线、检索/图谱/血缘、Agent/Skill/OneSQL、Eval 飞轮、执行护栏与
  品牌收束），为每页生成独立 Qwen3 音频并以实测帧数决定页面 duration。富内容成片为
  `video/out/bi-wiki-rich-qwen3.mp4`，默认 `npm run render` 指向此版本；总长约 88 秒。
- 2026-07-17 确认上述富内容候选使用 Qwen VoiceDesign 分段采样，会让各页独立抽取音色；不能作为
  最终候选。当前改为每页从同一 Qwen 随机状态和同一声线描述开始采样，仍以实测音频帧数直接约束
  页面时长。新独立成片为 `video/out/bi-wiki-rich-qwen3-seeded.mp4`（5,243 帧、约 87.4 秒），默认
  `npm run render` 指向此版本；TypeScript 检查与 H.264 全量渲染已通过。旧版本均保留供人工试听。
- 2026-07-17 用户试听后确认“同一随机状态”的 VoiceDesign 方案仍有明显分段感，因此不作为最终方案。
  已下载并验证 Qwen3-TTS CustomVoice 固定 speaker `Vivian`，使用同一 speaker 重生八页完整文案；
  每段前后静音实测不超过约 90ms，页面边界仍由实际音频帧数驱动。当前候选为
  `video/out/bi-wiki-rich-qwen3-vivian.mp4`（6,393 帧、约 106.6 秒），默认 `npm run render` 指向它；
  TypeScript 与 H.264 全量渲染均已通过。旧候选保留，等待人工试听确认。
- 2026-07-17 用户继续指出固定 speaker 的逐段音频仍有“重新起句”的硬接感。最终策略改为一次
  Qwen CustomVoice `Vivian` 连续生成完整八页旁白（106.24 秒），而非按页合成；八个视觉切换点
  按该单条波形的自然句间停顿设置。当前候选为
  `video/out/bi-wiki-rich-qwen3-vivian-continuous.mp4`（6,374 帧、约 106.2 秒），默认
  `npm run render` 指向它；TypeScript 与 H.264 全量渲染均已通过。此前分段候选仅保留作历史对照。
- 连续版首轮人工试听发现 01:08（第五页 Agent）仍在句子结束前切页；该停顿被误判。2026-07-17
  已将该切点从 67.56 秒延至 70.62 秒，并同步修正后续页面时长，重渲染为
  `video/out/bi-wiki-rich-qwen3-vivian-continuous-v2.mp4`；默认 `npm run render` 已指向 v2，
  TypeScript 与 H.264 全量渲染通过。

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
