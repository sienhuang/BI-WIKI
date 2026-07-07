# Entity 语义模型(NL2SQL / 表知识)— 设计 + 样例

> 状态:设计稿。给 entity 表页加一层**语义模型**,让检索能找对表、NL2SQL 能写对 SQL。
> 现状:entity 页是纯 schema dump(基本信息 + 列清单 + 血缘),缺"机器/LLM 写 SQL 需要的语义"
> (粒度、列角色、业务别名、取值域、计算口径、JOIN 键、时间过滤、示例 SQL)。

---

## 1. 模型分两层存放

| 层 | 存哪 | 给谁用 |
|---|---|---|
| **结构化模型** | `frontmatter.semantic_model` | 程序 / NL2SQL **直接消费**(grain、列角色、join、time_column…) |
| **可读语义** | body 的几个段(业务用途/指标口径/示例SQL/别名) | 人读 + LLM 读 + **进检索**(让"付费设备留存"搜得到这张表) |

产出方式:**规则派生 + LLM 富化**。grain/refresh/命名解码靠规则;JOIN 键从字段级血缘提取;
业务别名/取值域/计算口径/示例SQL 由 LLM 基于「列注释 + 样本数据 + 血缘」生成,人工校验。

---

## 2. 结构化 schema(frontmatter.semantic_model)

```yaml
semantic_model:
  grain: [<唯一行键列…>]            # 一行代表什么(NL2SQL 去重/GROUP BY 的依据)
  grain_desc: <一句话>
  refresh: daily_full | daily_incremental | snapshot | realtime   # 命名约定解码(df/_di…)
  time_column: <主日期过滤列>
  time_format: <如 yyyy-MM-dd>
  partition_keys: [...]
  required_filters: [<查询通常必带的过滤,如全量快照必须选一天>]
  columns:                          # 每列的语义
    - name: <列名>
      role: key | dimension | measure | flag | time | partition | measure_special
      biz: <业务名>
      aliases: [<自然语言别名…>]     # NL→列 的关键,提升检索与 NL2SQL 命中
      examples: [<取值示例/枚举>]    # 写 WHERE 的依据
      values: {<码值: 含义>}         # 枚举/标志位
      note: <计算/解码说明>
  metrics:                          # 可派生指标 + 口径(SQL 表达式)
    - {name: <指标名>, expr: <SQL 表达式>, aliases: [...], note: <口径说明>}
  joins:                            # 从字段级血缘提取
    - {table: <库.表>, on: [<join键…>], type: dimension|source, note: <说明>}
```

`role` 取值:`key`(主键/join键)`dimension`(维度)`measure`(度量)`flag`(0/1 标志)
`time`(时间)`partition`(分区)`measure_special`(需解码的特殊度量,如位图)。

---

## 3. body 段格式

```
## 业务用途
<这张表是什么、典型用来回答什么问题>

## 粒度与刷新
一行 = <grain_desc>;<refresh 解码>;查询必须选 <required_filters>。

## 列语义(维度 / 度量 / 键)
<按 role 分组的列表,每列:业务名 | 别名 | 取值示例 | 说明>

## 指标口径
<指标 = SQL 表达式;关键算法说明>

## JOIN 关系
- <join键> → [[<库.表>]](<说明>)

## 典型问题 → SQL
- Q: <自然语言问题>
  SQL: <可执行 SQL>

## 业务别名
<词1>=<列1> | <词2>=<列2> | …
```

---

## 4. 完整样例:`msdk_ads.ads_pay_device_retention_df`

> ⚠️推断待校验 = 我从列名/注释/血缘推断,落地时 LLM 生成草稿 + 人确认。

### 4.1 frontmatter.semantic_model

```yaml
semantic_model:
  grain: [did, app_id, logymd]                     # ⚠️推断:一台设备/某app/某天一行
  grain_desc: 一台设备在某 app、某天的状态(每日全量快照)
  refresh: daily_full                              # df 后缀 → 每日全量快照
  time_column: logymd
  time_format: yyyy-MM-dd
  partition_keys: [logymd, app_id]
  required_filters:
    - "logymd = 指定日期(全量快照,必须选一天)"
    - "app_id = 指定游戏"
  columns:
    - {name: did,                role: key,             biz: 设备ID,      aliases: [设备, device], note: 设备唯一标识 / join 键}
    - {name: app_id,             role: partition,       biz: 应用ID,      aliases: [app, 游戏],    examples: ["4460"]}
    - {name: logymd,             role: time,            biz: 日期分区,    aliases: [日期, 天]}
    - {name: first_mt_country,   role: dimension,       biz: 首次归因国家, aliases: [国家, 归因国家], examples: [US, ID, BR]}
    - {name: first_media_source, role: dimension,       biz: 首次归因渠道, aliases: [渠道, 媒体, 买量渠道]}
    - {name: os,                 role: dimension,       biz: 操作系统,    aliases: [系统, 平台],    examples: [android, ios]}
    - {name: client_version,     role: dimension,       biz: 客户端版本,  aliases: [版本]}
    - {name: package_name,       role: dimension,       biz: 游戏分包名,  aliases: [分包, 包名]}
    - {name: createdate,         role: time,            biz: 设备新增时间, aliases: [新增日期]}
    - {name: is_pay_device,      role: flag,            biz: 是否付费设备, aliases: [付费设备, 是否付费], values: {1: 付费, 0: 非付费}}
    - {name: active_info,        role: measure_special, biz: 活跃位图,    aliases: [活跃, 留存],
       note: "⚠️推断:位图,第N位=新增后第N日是否活跃;算 N 日留存需位运算解码"}
  metrics:
    - {name: 设备数,     expr: "count(distinct did)"}
    - {name: 付费设备数, expr: "count(distinct did) filter (where is_pay_device = 1)", aliases: [付费设备]}
    - {name: N日留存率,  expr: "解码 active_info 第 N 位 = 1 的设备数 / 设备数", note: "⚠️推断:需位运算 / UDF"}
  joins:                                           # 从字段级血缘提取
    - {table: msdk_dim.dim_basic_device_df, on: [did], type: dimension, note: 设备维表(4 条字段级边)}
    - {table: msdk_dwm.dwm_active_device_df, on: [did], type: source,    note: 活跃明细来源(1 条字段级边)}
```

### 4.2 body 段

```
## 业务用途
设备粒度的付费 + 活跃留存全量表(ADS 应用层)。每日全量快照记录每台设备的归因属性
(国家/渠道/版本)、是否付费设备、以及活跃位图。用来回答:付费设备的 N 日留存、
按国家/渠道/版本看付费设备分布与留存。

## 粒度与刷新
一行 = 一台设备在某 app、某天的状态;df = 每日全量快照(非增量);
查询**必须**选定 `logymd`(某一天)与 `app_id`(某游戏),否则会跨快照重复计数。

## 列语义(维度 / 度量 / 键)
- 键:`did`(设备ID,去重/join 用)
- 分区:`logymd`(日期)、`app_id`(游戏)
- 维度:`first_mt_country`(国家)、`first_media_source`(渠道)、`os`、`client_version`、`package_name`
- 标志:`is_pay_device`(1=付费设备)
- 特殊度量:`active_info`(活跃位图,需解码算留存)

## 指标口径
- 设备数 = `count(distinct did)`
- 付费设备数 = `count(distinct did) filter (where is_pay_device = 1)`
- N 日留存率 = 解码 `active_info` 第 N 位 = 1 的设备数 ÷ 设备数   ⚠️推断,口径待确认

## JOIN 关系
- `did` → [[msdk_dim.dim_basic_device_df]](设备维表,补设备属性)
- `did` → [[msdk_dwm.dwm_active_device_df]](活跃明细来源)

## 典型问题 → SQL
- Q: MLBB(app_id=4460)2026-06-09 美国的付费设备数
  SQL:
    SELECT count(distinct did) AS 付费设备数
    FROM msdk_ads.ads_pay_device_retention_df
    WHERE logymd = '2026-06-09' AND app_id = '4460'
      AND first_mt_country = 'US' AND is_pay_device = 1;
- Q: 按渠道看付费设备分布
  SQL:
    SELECT first_media_source, count(distinct did) AS 付费设备数
    FROM msdk_ads.ads_pay_device_retention_df
    WHERE logymd = '2026-06-09' AND app_id = '4460' AND is_pay_device = 1
    GROUP BY first_media_source ORDER BY 付费设备数 DESC;

## 业务别名
国家=first_mt_country | 渠道=first_media_source | 付费设备=is_pay_device |
活跃/留存=active_info | 系统/平台=os | 版本=client_version | 游戏=app_id
```

---

## 5. 这层模型如何被消费

- **检索找对表**:业务用途/别名进了正文 → 搜"付费设备留存""按渠道付费分布"能命中本表(现在搜不到,正文只有英文列名)。
- **NL2SQL 写对 SQL**:结构化的 grain / required_filters / 列 role / metrics.expr / joins / time_column
  → LLM 有据可依:知道必须按 logymd+app_id 过滤、去重用 did、付费设备数怎么算、跟谁 join。

---

## 6. 落地两条路(待定)

1. **升级 `enrich` step**:ingest 时就为每张表生成语义模型(`frontmatter.semantic_model` + body 段)。新表自动建模。
2. **refine 的 modeling 模式**:对已入库存量表批量补建模(复用聚类/并发/预算/回写那套)。

两条可并存:enrich 管新表、refine 补存量。`semantic_model` 同样要 **carry-forward**(re-ingest 不丢,像 weight_pin / derived_insights)。

---

## 7. 待拍板

1. **schema 字段**:§2 的字段够不够?要不要加 `sample_rows`(样本行)、`update_lag`(就绪时延)、`sensitivity`(列敏感级,已有"敏感"列可并入)?
2. **粒度/口径来源**:`active_info` 这类特殊语义,LLM 多半推不准 → 是否接入"样本数据 + 现有 SQL 用法(从血缘/查询日志)"辅助?
3. **先做哪条路**:enrich 升级(新表) vs refine modeling(存量)?建议先 refine 补存量(量大、价值集中),enrich 后补。
