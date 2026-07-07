# 上下文感知排序 + 偏好记忆 — 设计文档

> 状态:设计稿(未实现)。本文件只描述设计与操作路径,不含已落地代码。
> 背景:同一个查询(如 `dau`),当前排序只有 `语义相关度 × 全局重要度`,缺两层信号:
> ① **权威性**——`ml_temp.*` 个人/临时表会从向量路浮上来,压过权威源表;
> ② **使用者身份**——无论谁搜结果都一样,无法做到"jaxzhong 搜 → 自己的表靠前 / AI 组搜 → mtai 靠前"。
> 且随着使用,系统应当**记忆每个用户的偏好**,越用越准。

---

## 1. 目标 / 非目标

**目标**
- 排序在现有 `相关度 × 重要度` 之上,叠加 **上下文加权(用户身份 + 学习到的偏好)**。
- temp/个人表默认降权,但**对其 owner 本人豁免**(你自己的临时表对你不是噪声)。
- 提供**偏好记忆闭环**:随点击/采纳等交互,自动学到每个用户的偏好并反哺排序。
- 全程**向后兼容**:无任何身份/偏好信号时,上下文加权 = 1.0,排序与今天一致。

**非目标(本期不做)**
- 不做全局重排模型(LTR / 神经排序);先用可解释的乘性规则 + 轻量学习。
- 不改两路召回(关键词 + 向量)与融合本身,只在其**之后**加 re-rank 阶段。
- 不引入独立用户中心;身份取自现有登录态(principal)。

---

## 2. 核心模型:四因子乘法 + 一个 re-rank 阶段

在现有 `hybrid_search` 融合排序**之后**,加一个统一的 re-rank:

```
final = fused_rel(kw, vec) × global_importance × context_boost(user, page)

context_boost = authority_factor × identity_factor × learned_factor
```

- 三个 factor 都是**围绕 1.0 的乘性系数**;**无对应信号时 = 1.0** → 完全向后兼容、可单独灰度/关闭。
- 乘性 + 围绕 1.0 的好处:每层独立、可叠加、可解释(能说清"这条为什么排这")、任一层缺省不影响其它。

> 关键洞察:**A(权威性)与 B(身份)天然耦合在一起**——temp 表对所有人默认降权,
> 但 `identity_factor` 会在"owner 是当前用户"时把这个惩罚抵消甚至反超。一套机制同时解决两个问题。

---

## 3. authority_factor —— 权威性层(对应问题 A)

对"个人/临时/未确认"的页**软降权**(系数 < 1),但**软**且**可被身份覆盖**:

| 信号 | 判定来源 | 默认效果 |
|---|---|---|
| 临时库 | db-prefix 命中 `*_temp` / `*_dev` / `*_test` | ×0.4 |
| 未确认分层 | `frontmatter.layer` ∈ {`(待确认)`, 空} | ×0.6 |
| 个人表 | 表名含人名片段 / `frontmatter.owner` 为个人而非团队账号 | ×0.7 |
| 权威源 | layer ∈ {ODS, DWD, DWS, ADS, DIM} 且非 temp | ×1.0(不罚) |

- **软惩罚,不硬过滤**:temp 表不是垃圾,只是默认不该压过权威源;你提到"temp 有时是临时但有用的",所以保留它、只降权。
- **身份豁免**:若 `page.owner == 当前用户`(或表名含其用户名)→ authority penalty 置 1.0(见 §4)。
- 这层**纯规则、零身份依赖**,可第一步先上,立即改善默认排序。

> 注:现有 `table_render._auto_weight` 已按 layer/血缘/体量算了 `page.weight`(temp 已得 0.15)。
> 但 `weight` 只在融合**之后软乘一次**,向量路语义贴近的 temp 表仍可能浮上来。
> 本层是在 re-rank 阶段**再施加一次、且可被身份覆盖**的惩罚,补上向量路这个缺口。

---

## 4. identity_factor —— 身份层(对应问题 B)

**用户身份 profile**:身份直接取自登录态 **`Principal.nick`(MOA nickname,用户唯一识别 ID)**——
已由 `auth/moa.py` 解析,零额外成本。team 由 `nick → team` 映射或目录给出。

两类匹配,取较大者:

| 匹配 | 判定 | 效果 |
|---|---|---|
| 个人匹配 | `frontmatter.owner == nick`(表的负责人是当前用户) | ×1.8(强,且抵消 authority 惩罚) |
| 团队匹配 | 页 db-prefix ∈ 用户团队偏好前缀 | ×1.3(中) |
| 无关 | 都不命中 | ×1.0 |

**映射来源**
- `owner`:**必须来自真实表元数据,严禁用"表名人名模式"兜底**(决策)。
  - ⚠️ **现状阻塞**:主项目 33,897 页中 `frontmatter.owner` 覆盖率 = **0%** —— ingest 没把 owner 采进来。
  - 表带 `guid/qualified_name`,来自元数据目录(类 Atlas/DataHub),该类目录通常有 owner/负责人字段。
  - **前置任务**:在 introspect/元数据映射里把上游 owner 落进 `frontmatter.owner`,覆盖率上来后"个人匹配"才生效;
    在此之前 identity 层只有"团队匹配"可用。
- `team → 库前缀`:一张**可在线维护的映射表**(如 `ai → [mtai, adbi]`、`mlbb → [ml_ods, ml_dwd]`)。
  形态同 prompt/recipe 的"项目级可配 + 代码兜底",可走 API/前端改。key 用 `nick → team` 或团队直配。

效果示例(同一 `dau` 查询):
- 泛化用户:authority 让权威源 `*.gameserver_login` / `dwm_dau_di` 靠前,temp 沉底。
- `jaxzhong`:`jaxzhong_dau_*` 命中个人匹配 ×1.8 → 抵消 temp 惩罚 → 浮到前面。
- AI 组同学:`mtai.*` 命中团队匹配 ×1.3 → 相对靠前。

---

## 5. learned_factor —— 偏好记忆层(随使用变聪明)

> 这是你说的"记忆偏好的逻辑"。本质是**检索侧的自进化闭环**,与 dynamic-pipeline 的治理记忆同构:
> 系统不改代码,只靠**积累的交互数据**改排序。

**闭环三步**

1. **捕获交互事件**(以 chat 引用为主 —— 决策:采纳信号靠问答/LLM 交互结果,而非生点击)
   - **主信号(已现成):chat 问答的 `refs`**。`chat_stream` 每次回答都产出 `Message.references`(本次实际引用的页),
     会话带 `owner_uid` → 天然形成「某用户提问 → 实际被采纳的表」的高质量信号,**无需额外埋点即可起步**。
     可进一步用 LLM 判定该回答是否真用上了某 ref(过滤"检索到但没用上"的噪声)。
   - 次信号:外部调 search 接口 + LLM 交互的结果(若有)、显式置顶/收藏/踩。
   - 落 `search_event(uid, project_id, query, picked_slug, action, ts)`;chat 来源 action='chat_cite'。

2. **聚合成 per-(user, project) 偏好 profile**
   - 对 **db-prefix / layer / 具体表 / 主题簇** 累计亲和分(带时间衰减,近期权重高)。
   - 冷启动:profile 为空时用 §4 的静态身份信号兜底。

3. **反哺排序**
   - `learned_factor = 1 + α · normalized_affinity(user, page)`,α 控制学习强度上限(防过拟合到历史)。
   - 例:你总点 `adbi.*` 的 dau 表 → 下次 `adbi.*` 的 dau 表自动靠前,无需任何配置。

**原则**
- **单一真相来自事件**;§4 的静态配置只做冷启动种子。
- **衰减 + 上限**:近期偏好优先,且 learned_factor 有封顶,避免信息茧房("只看见自己常看的")。
- **可解释 + 可重置**:每个 boost 能追溯到哪条事件;用户可清空自己的偏好。

---

## 6. 数据模型

```sql
-- 用户身份 + 偏好(冷启动靠静态字段,运行期由事件聚合写 prefs)
user_profile(
  uid, project_id,
  username, team,              -- 解析自登录态 / 目录
  prefs JSONB,                 -- {prefix: score, layer: score, slug: score, ...} 聚合后的亲和
  updated_at);

-- 团队 → 偏好库前缀(可在线配,代码兜底)
team_prefix_map(
  id, project_id NULL,         -- NULL = 全局默认
  team, prefixes JSONB,        -- ["mtai","adbi"]
  active, updated_at);

-- 交互事件流(偏好记忆的原料)
search_event(
  id, uid, project_id,
  query, picked_slug, action,  -- 'click'|'adopt'|'pin'|'down'
  rank_pos INT,                -- 被点时所在名次(用于纠偏)
  ts);
```

`prefs` 可现算也可物化;早期现算(事件量小),量大后定时聚合进 `prefs`。

---

## 7. 落点 / 改动面(实现时)

1. **身份透传**:检索调用链(`/search`、chat)把 `principal.uid` 传进 `hybrid_search`(目前没传)。
2. **re-rank 阶段**:`hybrid_search` 融合排序后,对候选池逐页算 `context_boost` 再排序输出。
   - `context_boost` 内部依次算 authority / identity / learned 三因子。
3. **事件上报**:前端点击/采纳结果 → `POST /projects/{id}/search-events`;后端落 `search_event`。
4. **偏好聚合**:触发式或定时把 `search_event` 聚合进 `user_profile.prefs`(带衰减)。
5. **映射维护**:`team_prefix_map` 的 CRUD API + 前端(复用 prompt/recipe 的"项目级可配"范式)。
6. **可解释**:`SearchHit` 附带 `why`(命中了哪些 boost),前端可展示"为什么排这"。

---

## 8. 分阶段(每阶段无信号=1.0,可灰度、向后兼容)

| 阶段 | 内容 | 交付物 |
|---|---|---|
| **P1 权威性** | `authority_factor` 纯规则(temp/dev/test/未确认层软降权);re-rank 阶段骨架 | 默认排序立刻改善,temp 不再从向量路压过权威源;零身份依赖 |
| **P2 身份** | 透传 `uid`;`identity_factor`(username 个人匹配 + `team_prefix_map` 团队匹配);owner 落 frontmatter | 同一查询按身份不同排序;你自己的 temp 表对你豁免 |
| **P3 偏好记忆** | `search_event` 捕获 + 聚合 + `learned_factor` + 上报 API + 前端埋点 | 越用越准的检索闭环;可解释、可重置 |

---

## 9. 关键设计原则(一页速记)

- **乘性、围绕 1.0、可叠加、可关**:四因子相乘,任一缺省 = 1.0,互不耦合、可独立灰度。
- **软惩罚 + 身份覆盖**:temp 默认降权,但 owner 本人豁免——一套机制同解 A 与 B。
- **单一真相来自事件**:静态配置(team→prefix)只做冷启动种子,长期靠交互学习。
- **防茧房**:learned_factor 有衰减与封顶,保证权威源与新表仍有出头机会。
- **可解释 + 可重置**:每条结果能追溯 boost 来源;用户可清空个人偏好。
- **复用现有范式**:`team_prefix_map` 的"项目级可配 + 代码兜底 + 在线改",与 prompt/recipe 一致。

---

## 10. 决策记录 + 待办

**已定**
1. **身份来源**:取 `Principal.nick`(MOA nickname),已现成。team 由 `nick → team` 映射。
2. **owner 不许用名字兜底**:`frontmatter.owner` 必须来自真实元数据。
3. **采纳信号**:以 chat 问答的 `refs`(被引用的页 + 会话 owner_uid)为主,而非生点击。

**待办 / 阻塞**
- 🔴 **owner 采集(阻塞个人匹配)**:现覆盖率 0%。需确认上游元数据目录(有 guid/qualified_name)
  是否暴露 owner/负责人;若有 → 在 introspect 映射里落进 `frontmatter.owner`,这是 P2 个人匹配的前置。
  在它完成前,identity 层只有"团队匹配"生效。
- **team 映射来源**:`nick → team`、`team → 库前缀` 从哪来(人工配 / 公司目录)?先做可在线配的映射表。
- **chat ref 的"真采纳"判定**:是否引入 LLM 二次判定(回答是否真用上某 ref),还是先把所有 ref 都当弱采纳。
- **加权数值**:§3/§4 系数(0.4/0.6/1.8/1.3)先给默认,上线后按效果调,可做成可配。
