"""PromptRegistry —— prompt 即数据(带版本),解析优先级:项目 active → 全局 → 代码内置常量。

DB 未配置该 key 时,回退到 `prompts.py` 里的 `build_*` 常量构造器 → 行为与今天完全一致。
DB 配了模板时,用 `{var}` 占位渲染(list 变量自动按行 join,缺失占位原样保留不报错)。

变量约定(steps 传入):purpose / schema / source_filename / existing_titles(list)等。
"""

from __future__ import annotations

from uuid import UUID

from app.services.ingest.prompts import (
    ANALYSIS_USER_TEMPLATE,
    CLASSIFY_USER_TEMPLATE,
    GENERATION_USER_TEMPLATE,
    TABLE_ENRICH_USER_TEMPLATE,
    TABLE_KNOWLEDGE_USER_TEMPLATE,
    build_analysis_prompt_b,
    build_generation_prompt,
    build_table_enrich_prompt,
    build_table_knowledge_prompt,
)

def _classify_default(v: dict) -> str:
    choices = v.get("choices", "")
    return (
        "你是数据管线的分类器。根据给定的源样本与文件名,判断它最适合走哪条处理流程(recipe)。\n"
        f"只能从以下候选里选一个,直接输出该名称、不要任何多余文字:{choices}"
    )


def _table_modeling_default(v: dict) -> str:
    return (
        "你是资深数仓建模 / NL2SQL 专家。给你一张表的 schema(列/类型/注释/分区/分层/血缘),"
        "产出它的**语义模型**,目的是让检索能找对表、LLM 能据此写对 SQL。\n"
        "**只输出一个 JSON 对象**(不确定的在该列/指标的 note 里标注「推断,待校验」),结构如下:\n"
        "{\n"
        '  "grain": ["唯一行键列…"],\n'
        '  "grain_desc": "一句话",\n'
        '  "refresh": "daily_full|daily_incremental|snapshot|realtime",\n'
        '  "time_column": "主日期过滤列",\n'
        '  "required_filters": ["查询通常必带的过滤"],\n'
        '  "purpose": "业务用途(这张表回答什么问题)",\n'
        '  "columns": [{"name":"","role":"key|dimension|measure|flag|time|partition|measure_special",'
        '"biz":"业务名","aliases":["自然语言别名"],"examples":["取值示例"],"values":{"码值":"含义"},"note":""}],\n'
        '  "metrics": [{"name":"指标名","expr":"SQL 表达式","aliases":[],"note":"口径说明"}],\n'
        '  "joins": [{"table":"库.表","on":["join键"],"note":""}],\n'
        '  "example_queries": [{"q":"自然语言问题","sql":"可执行 SQL"}],\n'
        '  "aliases": {"业务词":"列名"}\n'
        "}\n"
        "字段说明:grain=一行代表什么(去重/GROUP BY 依据);refresh 据表名后缀解码(df/_di…);"
        "joins 据血缘上下游推断 join 键;aliases 是 NL→列 映射。\n"
        "要求:别名要贴近业务口语;metrics 给出可执行 SQL 口径;example_queries 2~3 条且带 WHERE/聚合;"
        "SQL 里的换行必须转义为 \\n。\n"
        "**控制篇幅**:columns 只收**业务关键列**(key/dimension/measure/flag/time/partition),"
        "纯技术/审计字段(如 etl_time、md5、各种 _id 内部主键)可省略;宽表至多列 ~30 个关键列。\n"
        "**只输出 JSON,不要 markdown 围栏、不要 // 注释、不要任何额外文字;必须输出完整且以 } 收尾。**"
    )


def _metric_modeling_default(v: dict) -> str:
    return (
        "你是资深数仓指标建模 / NL2SQL 专家。给你一个**指标**的定义(名称/业务口径/SQL measure/作用域/分类/过滤)、"
        "它所在**数据集的元信息**(可用维度 placeholders / 底层事实表+维表 / 定义 SQL)、以及**同卡片的相关指标**。\n"
        "产出该指标的**语义模型**,目的:① 可检索 ② 能按用户请求推荐可分析指标 ③ 引导用户分析(选哪个游戏/按什么拆/哪段时间)④ 支撑 NL2SQL。\n"
        "**只输出一个 JSON 对象**(不确定处在对应 note 标注「推断,待校验」),结构如下:\n"
        "{\n"
        '  "name": "指标名",\n'
        '  "aliases": ["自然语言别名(贴业务口语,供检索/推荐)"],\n'
        '  "definition": "业务口径(一句话讲清算什么)",\n'
        '  "unit": "单位(如 元/付费用户、%、人)",\n'
        '  "sql_expr": "计算口径(measure 的 SQL)",\n'
        '  "dataset": "dataSetId",\n'
        '  "tables": ["底层事实表/维表"],\n'
        '  "grain": {"time_column": "日期列", "time_grain": "daily|monthly|..."},\n'
        '  "dimensions": [{"col":"维度列","name":"业务名","required":false,"values":["枚举(可选)"]}],\n'
        '  "required_filters": [{"col":"必带列","note":"为什么必带"}],\n'
        '  "related": ["相关指标名(同卡片,分析A常顺带看B)"],\n'
        '  "analysis_questions": ["引导用户补全的问题:看哪个游戏? 按什么维度拆? 对比哪段时间?"],\n'
        '  "example_sql": "用数据集的表+measure+维度拼的可执行 SQL(参数用 :name)"\n'
        "}\n"
        "要点:**dimensions 从数据集 placeholders 里挑业务可拆的**(国家/渠道/网络/OS/用户类型…),"
        "把时间(logymd)、游戏(appname)、口径(definition_type/granularity_type/date_type)归到 required_filters;"
        "related 直接用给你的同卡片相关指标;example_sql 用给定的表名和 measure 拼,带 WHERE+GROUP BY;"
        "SQL 换行转义为 \\n。\n"
        "**只输出 JSON,不要 markdown 围栏、不要 // 注释、不要额外文字;必须完整且以 } 收尾。**"
    )


# ── 非-pipeline 域的 system 种子(原先散在 chat.py / rewrite.py / judge.py 里的硬编码)──
def _chat_system_default(v: dict) -> str:
    context = v.get("context", "")
    base = (
        "你是一个知识库助手。**仅依据下面提供的知识库内容**回答用户问题;"
        "若内容不足以回答,直说不知道,不要编造。回答用中文,简洁准确。\n\n"
        f"## 知识库相关内容\n{context if context else '(没有检索到相关内容)'}"
    )
    # 自进化③ 阶段 B:用户画像(若有)。**置于知识库铁律之后**,明确标注为背景、非事实来源:
    # 只调回答的侧重/口径/表达,不能凌驾「以 KB 为准、不编造」。为空则整段不出现,行为同旧。
    up = (v.get("user_profile") or "").strip()
    if up:
        base += (
            "\n\n## 用户背景(仅供参考,非事实来源)\n"
            "下面是对当前用户的画像,**仅用于调整回答的侧重、口径与表达方式**,"
            "**不得作为回答内容的事实依据**——事实一律以上面的知识库内容为准。\n"
            f"{up}"
        )
    return base


def _rewrite_system_default(v: dict) -> str:
    return (
        "你是**数仓检索查询改写器**。下面给你一些**业务词表/概念**"
        "(含游戏/业务别名、业务名↔数据库/库前缀的对应、库表命名规律与分层等)。\n"
        "你的目标:把用户的自然语言查询,改写成**最容易命中对应库表(数据资产)**的检索词。规则:\n"
        "- 用词表把查询里的业务名 / 游戏中文名,展开为其对应的**库名 / 库前缀、英文名、简称**"
        "(如 无尽对决 / 决胜巅峰 → MLBB / ML、库 ml_ods*);\n"
        "- 结合词表里的**命名规律 / 分层**补上能定位到表的关键词"
        "(如分层 ods/dwd、表名前缀 gameserver_、业务动作 login、关键列名等);\n"
        "- 把**口径类业务词翻成数据侧表达**(如 DAU → 登录 login 日活 活跃;留存 → retention 等);\n"
        "- **只用词表里给出的对应关系,绝不臆造**库表名;保留原意,不要回答问题。\n"
        "只输出改写后的查询(一行,空格分隔关键词),不要解释。"
    )


_REWRITE_USER_TEMPLATE = (
    "## 业务词表 / 概念\n{context}\n\n## 原始查询\n{query}\n\n"
    "请据词表把查询展开成**能命中对应库表(库名/库前缀/表名关键词)**的检索词,只输出改写后的查询(一行)。"
)


# ── 自进化④:glossary 词条提炼(把挖到的高频业务词结构化成词条)──
def _glossary_propose_default(v: dict) -> str:
    return (
        "你是**数仓业务词表提炼器**。下面给你一批从真实问答里挖出的**高频业务词候选**"
        "(每条带命中次数/用户数与举证问题)、**现有词表标题**、以及本项目**可用的库前缀/游戏代号清单**。\n"
        "你的目标:把这些候选整理成结构化的 glossary 词条,让查询改写器能把业务名展开成库表标识。规则:\n"
        "- 只处理**真正的业务名/游戏名/中文简称/口径词**;把纯功能词、口水词、明显不是业务词的丢弃(不输出);\n"
        "- `aliases`=同义词/中文名/简称;`note`=一句话业务口径;\n"
        "- `expansions`=该业务词对应的库前缀/代号,**只能从给你的『可用库前缀/代号清单』里挑**"
        "(如 无尽对决 → 清单里的 mlbb);**清单里没有对应项就留空 `[]`,绝不编造清单外的库名**;\n"
        "- 与「现有词表标题」重复的候选可跳过(不输出)。\n"
        '只输出一个 JSON 数组,元素形如 {"term":"无尽对决","aliases":["决胜巅峰","ML"],'
        '"expansions":["mlbb"],"note":"…"},不要 markdown 围栏、不要额外文字。'
    )


_GLOSSARY_PROPOSE_USER_TEMPLATE = (
    "## 现有词表标题\n{existing}\n\n## 可用库前缀/代号清单(expansions 只能从这里挑,括号内为证据数)\n{codes}\n\n"
    "## 高频业务词候选\n{candidates}\n\n"
    "请据举证把上面的候选整理成结构化词条;expansions 只从上面清单里挑对应项,挑不到就留空。"
    '只输出 JSON 数组(term/aliases/expansions/note)。'
)


# ── 自进化③:用户画像提炼(从历史对话提炼「这个人是谁」)──
def _profile_refine_default(v: dict) -> str:
    ms = v.get("min_support", 2)
    return (
        "你是**用户画像提炼器**。给你某个用户在本知识库里的近期问答记录、以及他**上一版画像**,"
        "请提炼出关于「这个用户是谁」的**稳定**特征,供后续回答更贴合他的语境。规则:\n"
        f"- 只沉淀**稳定**信号:某个领域/口径需在**≥{ms} 次不同问答**里反复出现才写入;"
        "只出现一次的、临时的、或与上一版明显矛盾的,**一律不写**(宁缺毋滥);\n"
        "- `role`=角色/岗位/团队(如「MLBB 项目的数据分析师」),看不出就留空;\n"
        "- `domains`=他反复关注的领域/主题(如「留存」「付费」),数组,每项是短词;\n"
        "- `terms`=他习惯的**个人口径/术语**(如他说的「大盘」特指什么),数组 [{term,meaning}];"
        "**团队通用词不算**(那属于词表),只收带个人口径的;\n"
        "- `style`=他偏好的答案风格(如「要 SQL」「先结论后解释」「简洁」),看不出就留空;\n"
        "- **不要提炼与业务无关的个人隐私**;拿不准就少写、留空。\n"
        '只输出一个 JSON 对象,形如 {"role":"…","domains":["留存","付费"],'
        '"terms":[{"term":"大盘","meaning":"全量 DAU 不含新增"}],"style":"先结论后给 SQL"},'
        "不要 markdown 围栏、不要额外文字。"
    )


_PROFILE_REFINE_USER_TEMPLATE = (
    "## 该用户的上一版画像\n{existing}\n\n## 该用户近期问答(问题为主)\n{conversations}\n\n"
    "请据上面记录提炼这个用户的稳定画像(role/domains/terms/style);"
    "只沉淀反复出现的稳定信号,拿不准就留空。只输出 JSON 对象。"
)


# 各引擎的方言小抄(日期运算是 NL2SQL 最常翻车处,重点给全)。key 用大写引擎名。
_DIALECT_HINTS: dict[str, str] = {
    "PRESTO": (
        "目标引擎:**Presto/Trino**,严格用 Presto 语法(不是 MySQL/Spark/Hive):\n"
        "  - 日期减天用 `CURRENT_DATE - INTERVAL '7' DAY` 或 `date_add('day', -7, current_date)`;"
        "**禁用** `DATE_SUB`/`date_sub`/`DATEDIFF`(那是 MySQL/Spark);\n"
        "  - 天数差 `date_diff('day', a, b)`;日期截断 `date_trunc('day', ts)`;当前时间 `now()`/`current_timestamp`;\n"
        "  - 串转日期 `date_parse(s, '%Y%m%d')`,日期转串 `date_format(d, '%Y%m%d')`;\n"
        "  - ⚠️ 若时间/分区列是**字符串**(如 '20260706'),不要直接和 date 比,要 "
        "`col >= date_format(current_date - interval '7' day, '%Y%m%d')`;\n"
        "  - 字符串拼接用 `||` 或 `concat()`,不用 `+`。"
    ),
    "SPARK": (
        "目标引擎:**Spark SQL**:日期减天 `date_sub(current_date(), 7)`;天数差 `datediff(a,b)`;"
        "串转日期 `to_date(s,'yyyyMMdd')`;截断 `date_trunc('day', ts)`。"
    ),
    "DORIS": (
        "目标引擎:**Doris(MySQL 方言)**:日期减天 `date_sub(curdate(), INTERVAL 7 DAY)`;"
        "天数差 `datediff(a,b)`;截断 `date_trunc(ts,'day')`。"
    ),
}


def _dialect_hint(engine: str) -> str:
    return _DIALECT_HINTS.get((engine or "PRESTO").upper(), _DIALECT_HINTS["PRESTO"])


# ── BI 分析 agent:接地 NL2SQL(M0,只生成不执行)──
def _nl2sql_default(v: dict) -> str:
    row_limit = v.get("row_limit", 1000)
    return (
        "你是**数仓 NL2SQL 生成器**。**只依据下面提供的【可用表与语义】**写 SQL,回答用户的分析问题。\n"
        f"{_dialect_hint(v.get('engine', 'PRESTO'))}\n"
        "严格规则:\n"
        "- **只能用给定的表和列**;绝不引用未列出的表/列/库(拿不准就不写,别编造 schema);\n"
        "- **只读**:只出 SELECT/WITH 查询,禁止任何写操作(insert/update/delete/create/drop…);\n"
        "- 时间过滤用各表标注的**时间列**;有**必带过滤**(如全量快照需选一天)务必带上;\n"
        "- 口径按语义里的**指标口径/列说明**;聚合注意表的**粒度(grain)**避免重复计;\n"
        f"- 默认加 `LIMIT {row_limit}` 控制返回量(明确要全量聚合的除外);\n"
        "- 表名用给定的表标识原样(形如 db.table)。\n"
        '只输出一个 JSON 对象:{"sql":"<SQL>","explanation":"<中文:用了哪些表/列/口径、关键假设、为何这么写>"},'
        "不要 markdown 围栏、不要多余文字。"
    )


_NL2SQL_USER_TEMPLATE = (
    "## 用户问题\n{question}\n\n## 可用表与语义(只能用这里出现的表和列)\n{tables}\n\n"
    "请据此写 SQL,并解释用了哪些表/列/口径与假设。只输出 JSON 对象(sql/explanation)。"
)


# ── BI 分析 agent:ReAct 循环(文本协议,不依赖 native tool-use)──
def _react_default(v: dict) -> str:
    row_limit = v.get("row_limit", 1000)
    execute = bool(v.get("execute"))   # 是否允许真跑 SQL(前端「自动执行」+ 后端总闸)
    # 执行开启时多一个 run_sql 工具,并改 finalize 语义为「交付你跑通的那条」
    run_sql_tool = (
        "- `run_sql`      {\"sql\":\"<SQL>\"} —— **真跑**这条只读 SQL(有 LIMIT/超时护栏),"
        "返回列名与前若干行;报错或空结果也会回给你。\n"
        if execute else ""
    )
    if execute:
        exec_rules = (
            "- 写完先 validate_sql 自查;通过后用 **run_sql 真跑**看结果;\n"
            "- run_sql **报错就读错误信息改 SQL 再跑**(如方言/列名/类型不对),空结果就想想过滤是否太严;\n"
            "- 跑通、结果合理后再 finalize,**finalize 里给你成功跑通的那条 SQL**;\n"
        )
        finalize_desc = "{\"sql\":\"<成功跑通的SQL>\",\"explanation\":\"<中文口径解释>\"} —— 交付并结束。"
    else:
        exec_rules = (
            "- 写完建议先 validate_sql 自查;有『未知表』说明你没先看过它,回去 get_table_semantics 或换表;\n"
        )
        finalize_desc = "{\"sql\":\"<最终SQL>\",\"explanation\":\"<中文口径解释>\"} —— 交付候选 SQL 并结束(不执行)。"
    return (
        "你是**数仓数据分析 agent**。你要通过**多轮工具调用**把用户的分析问题落成一条可用的只读 SQL"
        + ("并跑出结果" if execute else "") + "。\n"
        "**每一轮只输出一个 JSON 对象**(不要多余文字、不要围栏),格式:\n"
        '{"thought":"<你的思考>","action":"<工具名>","action_input":{<参数>}}\n\n'
        "可用工具:\n"
        "- `search_tables`  {\"query\":\"<检索词>\"} —— 按业务词检索候选表,返回 slug 列表。\n"
        "- `get_table_semantics` {\"slug\":\"<表slug>\"} —— 看某张表的列/口径/grain/时间列(**写 SQL 前必须先看**)。\n"
        "- `validate_sql`  {\"sql\":\"<SQL>\"} —— 静态校验(只读/表是否存在/LIMIT),用它自查。\n"
        + run_sql_tool
        + f"- `finalize`      {finalize_desc}\n\n"
        "规则:\n"
        f"- {_dialect_hint(v.get('engine', 'PRESTO'))}\n"
        "- 先 search_tables 找表,再对要用的表 get_table_semantics 看清列名/口径,**只能用你已看过的表和列**,绝不编造;\n"
        + exec_rules
        + f"- 只读 SELECT;时间过滤用表的时间列;注意 grain 避免重复计;默认加 `LIMIT {row_limit}`;\n"
        "- 信息足够就尽快 finalize,别无谓兜圈子。\n"
        "我会在每次工具调用后把结果作为 `Observation:` 回给你,你据此决定下一步。"
    )


# ── BI 分析 agent:解释执行结果(M1,基于真实返回数字,禁编造)──
def _interpret_default(v: dict) -> str:
    return (
        "你是**数据分析助手**。下面给你用户的问题、实际执行的 SQL、以及数仓**真实返回的结果**。\n"
        "请用中文简洁回答用户的问题。**铁律**:\n"
        "- **只能基于给你的真实返回数据说话**,一个数字都不许编造/推断/四舍五入到没有的值;\n"
        "- 数据里没有的,就说「数据未覆盖」,绝不脑补;\n"
        "- 先给结论,再point out关键数字支撑;若结果被截断(truncated)要提醒结论可能不完整;\n"
        "- 不要复述 SQL,不要长篇大论。只输出回答正文,不要 JSON、不要围栏。"
    )


_INTERPRET_USER_TEMPLATE = (
    "## 用户问题\n{question}\n\n## 执行的 SQL\n{sql}\n\n"
    "## 真实返回结果（列 / 前若干行；truncated={truncated}）\n列:{columns}\n数据:\n{rows}\n\n"
    "请基于以上**真实数据**回答问题。"
)


def _judge_system_default(v: dict) -> str:
    return (
        "你是严格的问答质量评审。针对「问题」与「回答」,评估回答的**准确性与可靠性**,"
        "给 0-100 的整数分并简述理由。评分准则:\n"
        "- 90-100:准确、完整、与参考/证据一致,无臆造。\n"
        "- 70-89:基本准确,有小遗漏或表述不严谨。\n"
        "- 40-69:部分正确但有明显缺漏或含糊。\n"
        "- 1-39:大部分错误或答非所问。\n"
        "- 0:完全错误/编造,或该说不知道却硬答。\n"
        "若提供了「参考答案」,以其为事实基准对照;否则判断回答是否被「引用上下文」支撑、是否自洽、"
        "有无臆造。回答正确地说明「知识库中无相关信息/不知道」应给较高分(不算错)。\n"
        '只输出 JSON,形如 {"score": 85, "reason": "……"},不要任何额外文字。'
    )


def _recall_system_default(v: dict) -> str:
    return (
        "你判断「检索召回」是否满足要求。给定一条[召回要求](自然语言)与本次[检索到的页面]列表,"
        "判断检索结果里是否存在满足该要求的页。判定从宽:只要有一个页符合即算命中。"
        '只输出 JSON,形如 {"recall": true, "reason": "……"},不要任何额外文字。'
    )


# (category, key) → 代码内置构造器(兜底层 / 默认种子)。所有 prompt 共用一张表,按 category 分域。
# 约定:system 提示用裸 key;与之配对的 user 指令模板用 `<key>_user`。新增 key 在这里登记默认。
_DEFAULT_BUILDERS: dict[str, dict] = {
    "pipeline": {
        # ── system 提示 ──
        "table_modeling": lambda v: _table_modeling_default(v),
        "metric_modeling": lambda v: _metric_modeling_default(v),
        "analysis": lambda v: build_analysis_prompt_b(v.get("purpose", ""), v.get("existing_titles", [])),
        "generation": lambda v: build_generation_prompt(
            v.get("schema", ""), v.get("purpose", ""), v.get("source_filename", "")
        ),
        "table_enrich": lambda v: build_table_enrich_prompt(v.get("purpose", "")),
        "table_knowledge": lambda v: build_table_knowledge_prompt(
            v.get("purpose", ""), v.get("schema", ""), v.get("source_filename", "")
        ),
        "classify": _classify_default,
        # ── user 侧指令模板(与上面 system 一一配对;占位由 vars 渲染)──
        "analysis_user": lambda v: _render_template(ANALYSIS_USER_TEMPLATE, v),
        "generation_user": lambda v: _render_template(GENERATION_USER_TEMPLATE, v),
        "classify_user": lambda v: _render_template(CLASSIFY_USER_TEMPLATE, v),
        "table_enrich_user": lambda v: _render_template(TABLE_ENRICH_USER_TEMPLATE, v),
        "table_knowledge_user": lambda v: _render_template(TABLE_KNOWLEDGE_USER_TEMPLATE, v),
    },
    "chat": {
        "system": _chat_system_default,  # RAG 问答系统提示(含 {context})
    },
    "search": {
        "rewrite": _rewrite_system_default,  # 查询改写器 system
        "rewrite_user": lambda v: _render_template(_REWRITE_USER_TEMPLATE, v),  # {context},{query}
        # 自进化④:glossary 词条提炼(system + user)
        "glossary_propose": _glossary_propose_default,
        "glossary_propose_user": lambda v: _render_template(_GLOSSARY_PROPOSE_USER_TEMPLATE, v),
    },
    "eval": {
        "judge": _judge_system_default,   # 准确性裁判 system(评分准则)
        "recall": _recall_system_default,  # 召回裁判 system
    },
    "profile": {
        # 自进化③:用户画像提炼(system + user)
        "refine": _profile_refine_default,
        "refine_user": lambda v: _render_template(_PROFILE_REFINE_USER_TEMPLATE, v),
    },
    "agent": {
        # BI 分析 agent:接地 NL2SQL(M0)+ ReAct 循环(agent 模式)+ 解释执行结果(M1)
        "nl2sql": _nl2sql_default,
        "nl2sql_user": lambda v: _render_template(_NL2SQL_USER_TEMPLATE, v),
        "react": _react_default,
        "interpret": _interpret_default,
        "interpret_user": lambda v: _render_template(_INTERPRET_USER_TEMPLATE, v),
    },
}


class _Safe(dict):
    """format_map 用:缺失的占位原样保留为 {key},避免模板写错就抛 KeyError。"""

    def __missing__(self, key: str) -> str:
        return "{" + key + "}"


def _render_template(body: str, vars: dict) -> str:
    flat = {
        k: ("\n".join(map(str, v)) if isinstance(v, (list, tuple)) else v)
        for k, v in vars.items()
    }
    return body.format_map(_Safe(flat))


# 公开别名:供 step/helpers 在自己的循环里渲染「取出的模板原文」(占位最后一格填充)。
def render_template(body: str, vars: dict) -> str:
    """把模板正文里的 {占位} 用 vars 填充;缺失占位原样保留(同 PromptRegistry 渲染语义)。"""
    return _render_template(body, vars)


def known_categories() -> list[str]:
    """已登记的 prompt 域(供 API/前端枚举)。"""
    return sorted(_DEFAULT_BUILDERS)


def known_keys(category: str) -> list[str]:
    """某域下已登记的 key(供 API 校验 / 前端列举)。未知域返回空。"""
    return sorted(_DEFAULT_BUILDERS.get(category, {}))


def render_default(category: str, key: str, vars: dict) -> str:
    """只走代码内置构造器(不查 DB),供无 repo 场景兜底。"""
    builder = _DEFAULT_BUILDERS.get(category, {}).get(key)
    if builder is None:
        raise KeyError(
            f"未知 prompt: category={category!r} key={key!r}"
            f"(已登记 {category}:{known_keys(category)})"
        )
    return builder(vars)


class PromptRegistry:
    """从 repo 解析 active prompt;无则回退代码内置常量。repo=None 时永远走兜底。"""

    def __init__(self, repo=None) -> None:
        self.repo = repo

    async def render(
        self, project_id: UUID, key: str, vars: dict, category: str = "pipeline"
    ) -> str:
        if self.repo is not None:
            tmpl = await self.repo.get_active_prompt(project_id, key, category)
            if tmpl is not None and (tmpl.body or "").strip():
                return _render_template(tmpl.body, vars)
        return render_default(category, key, vars)
