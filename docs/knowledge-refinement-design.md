# 知识库二次提炼(Knowledge Refinement)— 设计文档

> 状态:设计稿(未实现)。只描述设计与操作路径,不含已落地代码。
> 背景:知识库现状 = **3.3 万 entity 表堆着,高层知识极少**(finding 39 / concept 77)。
> 原因:抽取高层知识的 `knowledge` step 只在**每次 ingest 的那一小批表(≤40 张)**里跑一次,
> 从没人对**整个已入库语料**做跨表的"二次提炼"。本设计补上这个能力:
> 一个独立的 agent/job,扫已入库的 KB,产出更多 finding / concept / methodology / 治理项。

---

## 1. 目标 / 非目标

**目标**
- 对**已入库的全量 entity 页**做跨表二次提炼,产出 concept / finding / methodology / synthesis 页 + 治理项。
- **复用现有机制**(knowledge prompt / parse / dedup / persist / index / reviews),不另起炉灶。
- **增量、可重复**:只提炼新增/变动的簇,不重复生成已有知识。
- 作为**独立后台 job/agent** 跑(按需触发 / 定时),不进 ingest 热路径。

**非目标(本期不做)**
- 不重算 entity 表页本身(那是确定性渲染的事实页,二次提炼只**额外**产出抽象知识)。
- 不引入大模型微调 / 向量重训;用现有 embedding + LLM。

---

## 2. 与现有 `knowledge` step 的区别(核心)

| | 现有 `knowledge` step(`helpers._extract_table_knowledge`) | 二次提炼 agent |
|---|---|---|
| 输入 | 单次 ingest 的一批新表(`ctx.files`,≤40) | **整个已入库 KB(3.3 万 entity)** |
| 时机 | ingest 热路径内,每源一次 | 独立后台 job,按需/定时 |
| 视野 | 一批表内 | 跨库、跨域、全局 |
| 规模处理 | 无(批本来就小) | **必须聚类 + 采样 + 增量**,否则烧爆 |
| 去重 | 对本批 | **对已有全部 concept/finding** |

一句话:二次提炼 = 把现有 knowledge step **从"批内一次"升级成"全语料、聚类化、可迭代"**。

---

## 3. 架构:Select → Refine → Dedup → Persist → Review(可迭代)

```
[已入库 entity 页]
  └─ ① Select/Cluster:把 3.3 万表分成「可一起分析的簇」(见 §4)
       └─ ② Refine(每簇一次 LLM):喂簇内表摘要 → 产出 concept/finding/methodology/synthesis + 治理 REVIEW
            └─ ③ Dedup:对「已有全部 concept/finding 页」做向量判重,丢掉重复/近重复
                 └─ ④ Persist + Index:写新知识页 + 建边([[库.表]] 反链)+ 向量入库
                      └─ ⑤ Review:治理项落 review 队列(人裁决)
  └─ ⑥ 迭代:可多轮(本轮产出的 finding 再作为下一轮上下文,提炼更高层 synthesis)
```

- ②③④⑤ 基本是现有 step 的复用(`_extract_table_knowledge` 的 prompt、`parse_*_blocks`、dedup 块、persist、reviews)。
- 新增的只有 **① 聚类/选择** 和 **⑥ 迭代编排** 两块。
- 天然套进**动态 pipeline 框架**:做成一个新 recipe `kb-refine`,其"源"不是文件而是"已入库页的簇";
  或一个新 SourceProvider「列已入库页的簇」。Select/Refine/Dedup/Persist/Review 都是 step。

---

## 4. 聚类策略(Select)—— 把 3.3 万表收敛成几百个簇

分层聚类,先便宜后精细:

1. **库前缀 × 分层**(便宜、确定):`split('.',1)` 得库名(144 个)× `frontmatter.layer` → 几百个簇。早期只用这一层。
2. **命名规律**(便宜):同簇内再按表名前缀(`gameserver_` / `op_` / `ads_mla_` …)细分,聚同主题表。
3. **embedding 二次聚类**(贵、可选):库/分层切不开时,用表页向量做簇内聚类,把"语义同主题"的表聚一起。

每簇取摘要(复用 `_table_pages_digest`:全名/分层/列数/业务理解首段),数量超阈值(如 40)则**采样**(按重要度 weight 选代表表),控制单次 LLM 输入。

---

## 5. 治理产出(governance findings)—— 你要的"可被治理的信息"

二次提炼除了抽象知识,还专门产出**数据治理 finding**(落 finding 页 + REVIEW 项)。一眼可见的就有:

| 治理问题 | 检测信号(规则可先行,LLM 再补) | 现状 |
|---|---|---|
| 分层未确认 | `layer = (待确认)` | **16,368 张(48%)** |
| 环境泛滥/重复表 | 同表名跨 `*_test/_dev/_aliyun/_indev/_prod` 多套 | 大量 |
| 缺注释 | 表/字段 comment 为空占比高 | 待统计 |
| 孤儿表 | 无任何血缘上下游(连不上图谱) | 待统计 |
| 命名不一致 | 同语义不同命名 / 同前缀语义漂移 | LLM 识别 |
| 僵尸临时表 | `*_temp` 且久未更新(`last_collected_at` 老) | 待统计 |

- **规则先扫**(便宜、确定、可量化),把候选喂给 LLM 做归纳与措辞 → finding 页 + 可执行 REVIEW。
- 治理 finding 同时反哺**上下文排序**(见 `contextual-ranking-design.md`):被标"待治理/僵尸"的表降权。

---

## 6. 增量 + 规模/预算控制

- **增量**:每簇记一个「成员+内容 hash」;簇没变就跳过,不重提炼(同 ingest 的 scan_key 去重思路)。
- **优先级**:先提炼**高价值簇**(权威分层 ODS/DWD/ADS、被检索/被 chat 引用多的库),temp/test 簇靠后或跳过。
- **预算**:job 带 LLM 调用上限 / token 预算;按簇排队,受现有 `IngestJobRunner` 并发约束。
- **可重入**:job 中断可续(按簇游标),与 ingest 幂等思路一致。

---

## 7. 落点 / 改动面(实现时)

- **新 job 类型** `refine_knowledge`(与 ingest 同构):列簇 → 逐簇 refine → dedup → persist → review。
- **复用**:knowledge prompt(注册表 category=pipeline 已可在线改)、`parse_*_blocks`、dedup、persist、index、reviews。
- **新增**:聚类/选择模块、治理规则扫描器、迭代编排、簇增量游标。
- **触发**:API 按需触发 + 可选 `ScheduledImporter` 式定时;前端在 Pipeline 配置页加「二次提炼」入口。
- **可观测**:每轮产出多少新 finding/concept、命中多少治理项、花了多少 token。

---

## 8. 分阶段

| 阶段 | 内容 | 交付物 |
|---|---|---|
| **P1 规则治理扫描** | 纯规则扫已入库页 → 治理 finding(待确认层/环境重复/缺注释/孤儿表) | 零 LLM 成本,立刻产出一批可治理项;验证聚类/落库链路 |
| **P2 聚类 + LLM 提炼** | 库×分层聚类 → 逐簇 LLM 抽 concept/finding/methodology + dedup-vs-existing + 增量 | 高层知识页数量级提升;按需触发 job |
| **P3 迭代 + embedding 聚类** | 多轮提炼(finding→synthesis)、embedding 二次聚类、优先级/预算编排 | 更高层综述;成本可控的全语料覆盖 |

---

## 9. 与其它系统的关系

- **自进化闭环**:二次提炼是"系统自己读自己、提炼出新知识"的一环;治理 finding 经 review 裁决后沉淀为治理记忆。
- **上下文排序**(`contextual-ranking-design.md`):提炼出的 concept/finding 是高权威页(boost);治理标记的僵尸/待确认表降权。
- **动态 pipeline**(`dynamic-pipeline-design.md`):`kb-refine` 作为一条新 recipe,Select/Refine/… 作为新 step,复用框架。

---

## 10. 决策记录

1. **触发方式**:**API 按需 + 定时** 双支持。API 触发(前端按钮 / 外部调用)+ `ScheduledImporter` 式周期跑。
2. **聚类粒度**:**库×分层 + embedding 都要**。先用库×分层做粗簇(便宜、确定),簇内/切不开时再用 embedding 语义二次聚类。
3. **治理范围**:先做 P1 纯规则那几类(待确认层 / 环境重复 / 缺注释 / 孤儿表),免费、确定。
4. **形态**:**先做成现有框架内的后台 job**,但**架构上预留"以后拆成独立 agent"**——
   提炼核心(cluster→refine→dedup→persist→review)做成**自包含模块、只靠注入依赖**(repo/store/llm/vectors/embedder),
   不与 web app 内部耦合;将来整体搬进独立进程、指向同一 DB/API 即可,不用重写。
5. **预算**:单轮 token 上限 **≈ 500K**(1M 太大)。job 按簇排队,累计到上限即停,下轮续跑(簇游标增量)。

## 11. 架构要点:为"将来独立"而设计

- **核心包** `app/services/refine/`(纯逻辑,不 import web 层):
  - `cluster.py`:选簇(库×分层 + embedding 二次)。
  - `governance.py`:纯规则治理扫描器(P1)。
  - `refine.py`:逐簇 LLM 提炼编排(P2),复用 ingest 的 prompt/parse/dedup/persist。
  - `agent.py`:`RefineAgent` —— 构造时注入 `repo/store/llm/vectors/embedder + budget`,
    暴露 `run(project_id, scope, budget)`;**这就是将来独立进程的入口**。
- **app 内**:`RefineJobRunner`(同 `IngestJobRunner`)+ API + 定时器,都只是 `RefineAgent` 的**薄壳**。
  拆分时丢掉薄壳、保留核心包即可。
- 依赖全部经接口注入 → 单测可用 fake;独立部署时换真实实现指向同库。
