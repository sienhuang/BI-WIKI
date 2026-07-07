# 指标语义模型(Metric Model)— 设计 + 样例

> 状态:设计稿。目标:把 chart-index 抽出的"裸指标"升级成**可查询、可被请求推荐、可引导分析**的
> 指标语义模型,服务 NL2SQL 与指标查询。与 `entity-semantic-model-design.md`(表语义模型)同构,
> 对象换成「指标」。

---

## 1. 要解决的三件事

| 用途 | 要什么 |
|---|---|
| **查得到指标** | 别名/口径/分类进正文 → 搜"付费率""人均付费"能命中对应指标 |
| **按请求推荐可分析指标** | 用户说"看 MLBB 付费情况" → 召回该 scope/category 下相关指标(ARPPU/付费数/付费率…) |
| **引导式分析 + NL2SQL** | 每个指标带:**可分析维度(能按什么拆)+ 必选条件 + 时间粒度 + SQL 口径 + 引导问题** → 引导用户补全"哪个游戏/按什么拆/哪段时间",并据此拼出可执行 SQL |

裸指标页(现在的 `render_metrics`)只有"名称/口径/SQL/过滤/来源",**缺的是分析维度、相关指标、引导**——这正是"建模"要补的。

---

## 2. 模型分两层(同表语义模型)

| 层 | 存哪 | 给谁 |
|---|---|---|
| **结构化** | `frontmatter.metric_model` | 程序/NL2SQL 直接消费(SQL 口径、维度、必选过滤、时间粒度) |
| **可读/可检索** | body 段 | 人/LLM 读 + 进检索(别名、口径、引导问题、示例) |

产出 = **确定性(从 chart-index)** + **LLM 富化(分析层)**:
- 确定性:名称、scope、category、SQL 口径(measure)、数据集、时间列/粒度(date_type)、原始 filters → 维度、来源。
- LLM:NL 别名、单位、口径润色、**可分析维度的业务名**、**相关指标**、**引导问题**、**NL2SQL 模板/示例**。

---

## 3. 结构化 schema(frontmatter.metric_model)

```yaml
metric_model:
  name: ARPPU
  aliases: [人均付费, 每付费用户收入, average revenue per paying user]   # NL→指标 匹配
  scope: mlbb                       # 业务/游戏
  category: money
  definition: "(按天收入加和)/(按天付费玩家数加和)"   # 业务口径(hint)
  unit: "元/付费用户"                # LLM 推断
  sql_expr: "sum(pay_amt/100)/sum(pay_cnt)"            # 计算口径(measure)
  dataset: "300255"                 # 数据集/表(dataSetId)
  grain:
    time_column: logymd
    time_grain: daily               # 来自 date_type
  dimensions:                       # ★ 可分析维度(能 group by / 过滤)
    - {col: appname, name: 游戏/应用, required: true}
    - {col: granularity_type, name: 统计口径, values: [account, device]}
    - {col: country, name: 国家}    # 若该数据集支持
  required_filters:                 # 查询必带(否则口径错)
    - {col: appname, note: 必须选游戏}
    - {col: definition_type, note: 口径定义}
  related: [付费数, 活跃用户数, ARPU]    # 相关指标(同 chart/同 scope+category)
  analysis_questions:               # ★ 引导式提问
    - "看哪个游戏(appname)?"
    - "按国家 / 渠道 / 版本 拆分吗?"
    - "对比哪个时间段(logymd)?"
  example_sql: |
    SELECT sum(pay_amt/100)/sum(pay_cnt) AS arppu
    FROM ds_300255
    WHERE appname = :game AND logymd BETWEEN :start AND :end
  sources: ["src/views/.../const.ts:327"]
```

`dimensions` 与 `required_filters` 的区分是引导分析的关键:**required = 必须让用户先定的**(游戏/口径),
**dimensions = 可选的拆分轴**(国家/渠道/版本)。

---

## 4. body 段格式

```
# {name}({scope})

**别名**:{aliases}
**业务口径**:{definition}（单位 {unit}）
**计算**:`{sql_expr}`
**数据集**:{dataset} | 时间:{time_column}({time_grain})

## 可分析维度(能按什么拆)
- {dim.name} `{dim.col}`{(必选) if required}{ 取值 {values}}
...

## 相关指标
- [[{related metric slug}]] {名}
...

## 引导分析
想分析 {name}?先确定:① {required 维度} ② 按什么维度拆 ③ 哪段时间。

## 示例:问题 → SQL
- Q: {自然语言问题}
  ```sql
  {SQL}
  ```

## 来源
- {file:line}
```

---

## 5. 完整样例:`metric.mlbb.arppu`

> ⚠️推断待校验 = LLM 生成草稿、需人确认(单位/别名/相关指标等)。

### frontmatter.metric_model
```yaml
metric_model:
  name: ARPPU
  aliases: [人均付费金额, 每付费用户收入, ARPPU]      # ⚠️推断
  scope: mlbb
  category: money
  definition: "所选日期按天收入金额加和 / 按天付费玩家数加和"
  unit: "元/付费用户"                                # ⚠️推断
  sql_expr: "sum(pay_amt/100)/sum(pay_cnt)"
  dataset: "300255"
  grain: {time_column: logymd, time_grain: daily}
  dimensions:                                       # 来自 filters(去掉时间/必选)
    - {col: granularity_type, name: 统计口径, values: [account]}
    - {col: definition_type, name: 口径定义}
  required_filters:
    - {col: appname, note: 必须选游戏}
    - {col: logymd, note: 日期范围}
  related: [付费数(pay_cnt), 收入(pay_amt), ARPU]     # ⚠️推断:同 money 分类/同卡片
  analysis_questions:
    - "看哪个游戏(appname)?"
    - "口径粒度按 account 还是 device?"
    - "对比哪个时间段?"
  example_sql: |
    SELECT sum(pay_amt/100)/sum(pay_cnt) AS arppu
    FROM ds_300255
    WHERE appname = :game
      AND logymd BETWEEN :start AND :end
      AND granularity_type = 'account'
  sources: ["src/views/WeflyOverview/const.ts:327"]
```

### body(节选)
```
# ARPPU（mlbb）

**别名**:人均付费金额、每付费用户收入
**业务口径**:所选日期按天收入金额加和 / 按天付费玩家数加和(单位 元/付费用户)
**计算**:`sum(pay_amt/100)/sum(pay_cnt)`
**数据集**:300255 | 时间:logymd(日)

## 可分析维度(能按什么拆)
- 统计口径 `granularity_type`（取值 account）
- 口径定义 `definition_type`

## 相关指标
- [[metric.mlbb.pay_cnt]] 付费数
- [[metric.mlbb.pay_amt]] 收入
- [[metric.mlbb.arpu]] ARPU

## 引导分析
想分析 ARPPU?先确定:① 哪个游戏(appname,必选)② 口径粒度 ③ 哪段时间。

## 示例:问题 → SQL
- Q: MLBB 近 7 天 ARPPU
  SQL: SELECT sum(pay_amt/100)/sum(pay_cnt) ... WHERE appname='mlbb' AND logymd BETWEEN ...
```

---

## 6. 三大用途怎么被支撑

- **查得到**:别名/口径/分类进正文 → 搜"人均付费/付费率"命中指标页。
- **按请求推荐**:用户"看 MLBB 付费" → 检索召回 scope=mlbb & category=money 的指标(ARPPU/付费数/付费率),`related` 串起一组可一起分析的指标。
- **引导 + NL2SQL**:`required_filters` 引导用户先定游戏/时间;`dimensions` 告诉能按什么拆;`sql_expr`+维度+过滤 → LLM 拼出可执行 SQL。

---

## 7. 落地路径

1. **确定性层(已有大半)**:`metric_render.py` 已产出名称/口径/SQL/filters/来源;补:从 filters 拆出 `dimensions` vs `required_filters`、时间粒度、`related`(同 scope+category / 同 chart key 的指标)。
2. **LLM 富化层(新)**:一个 `metric_modeling` 步骤/模式(类比表的 `table_modeling`),给每个指标补 aliases/unit/口径润色/引导问题/示例 SQL,写回 `frontmatter.metric_model` + body 段(确定性 render + LLM 富化,carry-forward 不丢)。
3. **复用**:走 refine 的 modeling 模式那套(并发/预算/限流/独立脚本),对全量指标批量建模。

---

## 8. 待拍板

1. **维度从哪来**:目前只有 filters 里的列(appname/granularity_type/date_type…)。要不要接**数据集的字段表**(dataSetId → 列清单)拿到更全的可拆维度(国家/渠道/版本)?
2. **相关指标的口径**:同 chart key(一张卡里的)算相关,还是同 scope+category?或两者都算?
3. **确定性 vs LLM 的边界**:哪些必须人确认(单位/口径)?example_sql 要不要 LLM 生成(可能拼错表名)还是只给模板?
