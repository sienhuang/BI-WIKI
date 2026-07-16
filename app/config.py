"""集中配置。所有运行期参数从环境变量 / .env 读取(12-factor)。

后续里程碑会往 Settings 里逐步加字段:
  - M1: database_url
  - M3: openai_api_key / anthropic_api_key / ...
  - M4: storage_backend / storage_root
每个字段加进来时都会附带「为什么需要它」的注释。
"""

from functools import lru_cache
from pathlib import Path

from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# 项目根目录下的 .env。用绝对路径,确保无论从哪个工作目录启动(uv run / cron / 子目录)都能找到。
_ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=_ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",  # .env 里有未知键时忽略,而不是报错
    )

    # ── 应用 ──
    app_name: str = "bi-wiki"
    debug: bool = True
    # 日志级别:DEBUG / INFO / WARNING / ERROR / CRITICAL
    log_level: str = "INFO"
    # 日志输出:console 始终开;log_to_file=True 时额外写文件(按时间轮转)。
    log_to_file: bool = False
    # 日志文件路径(相对路径基于项目根解析,绝对路径原样使用)
    log_file: str = "logs/biwiki.log"
    # 轮转周期:midnight=每天零点切;也可用 H(每小时)/ D(每天)/ W0-W6(周一~周日)等。
    log_rotate_when: str = "midnight"
    log_backup_count: int = 7   # 保留的历史文件个数(过期自动删,默认留 7 份)

    # ── HTTP 服务 ──
    host: str = "127.0.0.1"
    port: int = 8010

    # ── CORS:允许哪些前端来源跨域调用本 API ──
    # 前后端分离后,浏览器里的前端(Vite 默认 5173)跨域请求后端(8000),
    # 必须在这里放行,否则会被浏览器拦掉。
    cors_origins: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

    # ── 数据库(PostgreSQL via asyncpg)──
    # 本地 docker:metadata-kb-postgres,端口 5432。BI-WIKI 专属库为 biwiki。
    # 真实部署请用 .env 覆盖,不要把生产密码提交进仓库。
    # 业务层只通过 WikiRepository 抽象访问数据,换库不影响上层代码。
    database_url: str = "postgresql+asyncpg://metadata_user:postgres123@localhost:5432/biwiki"
    # pytest 专用 PostgreSQL 库；必须以 _test 结尾。留空时测试兼容性回退为 database_url + _test。
    test_database_url: str = ""

    # ── 表级血缘库(MetaWIKI 落的字段级血缘所在 PG)──
    # 表页渲染时据此补上下游血缘。留空=关闭(渲染为占位,不阻断 ingest)。
    # asyncpg DSN,如 postgresql://user:pwd@localhost:5432/metadata_kb
    lineage_dsn: str = ""
    lineage_schema: str = "lineage"

    # ── LLM ──
    # provider: "openai"(OpenAI 兼容端点)| "cli"(本地 CLI 子进程,如 claude/codex)
    llm_provider: str = "openai"
    llm_model: str = "gpt-4o-mini"
    # OpenAI 兼容端点的 base_url(到 /v1 为止)。换成你的内网端点 / Ollama(http://localhost:11434/v1)等。
    llm_base_url: str = "https://api.openai.com/v1"
    llm_api_key: str = ""
    # 单次调用最大输出 token。None=不下发(随端点默认,常被截断到 2K/4K)。
    # 显式给较大值,避免宽表语义建模等长输出被网关默认上限截断。可经 .env LLM_MAX_TOKENS 覆盖。
    llm_max_tokens: int | None = 8192
    # CLI 模式:启动命令(prompt 经 stdin 传入,stdout 流式读出)。例:["claude", "-p"]
    llm_cli_command: list[str] = []

    # ── 对象存储 ──
    # storage_backend: "local"(本地目录)| "s3"(S3 / MinIO)
    storage_backend: str = "local"
    storage_root: str = "./data/storage"        # local 用
    # s3 用(参考 mock-manus;endpoint_url 留空=AWS,MinIO 填 http://localhost:9000)
    s3_endpoint_url: str = ""
    s3_region: str = "us-east-1"
    # 兼容两种命名:AWS 风格 S3_ACCESS_KEY 与腾讯 COS 风格 S3_SECRET_ID
    s3_access_key: str = Field(
        default="", validation_alias=AliasChoices("s3_access_key", "S3_SECRET_ID")
    )
    s3_secret_key: str = ""
    s3_bucket: str = "moonton-disk"

    # ── Embedding ──
    # provider: "local"(SentenceTransformer 进程内加载本地/HF 模型)| "remote"(OpenAI 兼容 /embeddings)
    embedding_provider: str = "local"
    # local: SentenceTransformer 模型名或本地路径;remote: API 的模型名
    embedding_model: str = "BAAI/bge-small-zh-v1.5"
    # remote 专用:
    embedding_base_url: str = "https://api.openai.com/v1"
    embedding_api_key: str = ""
    embedding_dim: int = 1536   # 仅 remote 用;local 的维度由模型自动决定

    # ── 向量库(Milvus,本地 docker:19530)──
    milvus_uri: str = "http://localhost:19530"
    milvus_collection: str = "biwiki_chunks"

    # ── Ingest ──
    # 单次喂给 LLM 的源文本上限(字符)。超过则截断,避免超上下文导致失败。
    # 完整的「长文档分块分析再合并」是后续里程碑的事;这里先做基础防护。
    ingest_max_source_chars: int = 60000
    # 向量化分块尺寸(字符):每块上限 max、下限 min。min 防止"每个标题切一刀碎成小块"
    # (embedding 噪声大);max 防止单块超出 embedding 模型上下文被截断。min < max。
    ingest_chunk_max_chars: int = 1500
    ingest_chunk_min_chars: int = 300
    # 入库自动去重阈值(向量余弦相似度):≥high 自动合并,[mid,high) 进审阅,<mid 正常建页。
    ingest_dedup_high: float = 0.92
    ingest_dedup_mid: float = 0.82
    # 同时在途的 ingest 任务上限。扫描时若在途任务已达此数,本轮暂不再加载新文件,
    # 等下一轮扫描再继续,避免一次性压入过多任务把后端打崩。
    ingest_max_concurrent: int = 10

    # ── 混合检索:加权 RRF 两路权重 ──
    # 偏语义召回就调大 vec_weight;偏精确匹配就调大 kw_weight。默认 1:1(等权,与原版一致)。
    search_kw_weight: float = 1.0   # 关键词路权重
    search_vec_weight: float = 1.0  # 向量路权重
    # 重要度阈值:>0 时检索当下就过滤掉页 weight < 该值的页(硬限定,缩小"大海")。
    # 0=不过滤(只靠软重排:页 weight 折进两路打分,核心表自然靠前)。
    search_min_weight: float = 0.0
    # 查询改写:用相关 concept(业务词表)作上下文,让 LLM 把业务名展开成库名/英文名/同义词再检索。
    search_rewrite_enabled: bool = False  # /search 默认是否改写(也可按请求显式开)
    search_rewrite_concepts: int = 3      # 改写时最多引用几个相关 concept 作上下文

    # ── 问答评估(对回答自动打分,做回归对比)──
    eval_max_concurrent: int = 2          # 同时在途的评测运行上限
    eval_schedule_enabled: bool = False   # 是否开启定时自动评测(默认关,手动触发为主)
    eval_interval_min: int = 0            # 自动评测间隔(分钟);0 或 schedule 关 = 不定时
    eval_check_interval_s: int = 300      # 定时器唤醒频率(秒)

    # ── 知识库二次提炼(治理扫描 / 跨表知识)──
    refine_schedule_enabled: bool = False  # 是否开启定时二次提炼(默认关,手动触发为主)
    refine_interval_min: int = 0           # 自动提炼间隔(分钟);0 或 schedule 关 = 不定时
    refine_check_interval_s: int = 300     # 定时器唤醒频率(秒)
    refine_budget_tokens: int = 500_000_000    # mode=refine 单轮 token 预算(用尽即停,下轮续)
    refine_concurrency: int = 5            # mode=refine 逐簇 LLM 提炼的并发上限

    # ── 自进化④:团队词表 → glossary 挖掘(从真实问答挖高频未覆盖业务词,建词条候选 review)──
    glossary_mining_enabled: bool = False     # 总开关(阶段 B 定时器用;阶段 A 手动触发不看它)
    glossary_mining_interval_min: int = 0     # 自动挖掘间隔(分钟);0 或 enabled 关 = 不定时(阶段 B 用)
    glossary_mining_check_interval_s: int = 300  # 定时器唤醒频率(秒,阶段 B 用)
    glossary_mining_lookback_days: int = 7    # 采样最近几天问答
    glossary_mining_min_freq: int = 1         # 候选词最少命中问题次数(护栏:滤一次性)
    glossary_mining_min_users: int = 1        # 候选词最少命中用户数(护栏:团队级而非个人口癖)
    glossary_mining_max_candidates: int = 20  # 每轮最多提多少候选(控 LLM 成本)
    glossary_mining_weak_score: float = 0.3   # 弱信号:检索最高 score 低于此算「检索勉强」

    # ── 自进化①:eval → refine 靶向闭环(读 eval 失败信号建靶向 review)──
    eval_feedback_enabled: bool = False       # 总开关(阶段 C 定时器用;阶段 A 手动触发不看它)
    eval_feedback_interval_min: int = 0       # 自动消费间隔(分钟);0 或 enabled 关 = 不定时(阶段 C 用)
    eval_feedback_check_interval_s: int = 300  # 定时器唤醒频率(秒,阶段 C 用)
    eval_feedback_weak_score: float = 60.0    # 答分低于此判「弱答」(阶段 B 用)
    eval_feedback_weak_folder_score: float = 60.0  # 类别均分低于此(连续 N 轮)判「弱类」(阶段 B 用)
    eval_feedback_min_runs: int = 2           # 「弱类」需连续几轮低分(滤单轮抖动护栏,阶段 B 用)
    eval_feedback_max_reviews: int = 20       # 每轮最多建多少 review(控噪音)
    eval_feedback_auto_build: bool = False    # 默认只建 review;true=高置信缺页自动建页(谨慎,阶段 B+)

    # ── 自进化③:用户/团队画像(从历史对话提炼「这个人是谁」)──
    profile_enabled: bool = False             # 定时器总开关(阶段 C 用;阶段 A 手动触发不看它)
    profile_interval_min: int = 0             # 自动提炼间隔(分钟);0 或 enabled 关 = 不定时(阶段 C 用)
    profile_check_interval_s: int = 300       # 定时器唤醒频率(秒,阶段 C 用)
    profile_inject_enabled: bool = False      # ⚠️ 是否把画像注入 system prompt;阶段 A 影子模式=false(只提炼不注入)
    profile_lookback_days: int = 30           # 提炼采样最近几天对话
    profile_min_turns: int = 10               # cadence:新增问答轮数达到才提炼(护栏:省成本/滤抖动)
    profile_min_support: int = 2              # 信号需跨几次问答复现才算稳定(软约束写进 prompt)
    profile_max_terms: int = 20               # 个人口径 terms 上限(控篇幅)
    profile_max_chars: int = 500              # 注入 system prompt 的画像文本上限(阶段 B 用)

    # ── BI 分析 agent(见 docs/bi-agent-design.md)。M0:接地 NL2SQL,只生成不执行 ──
    agent_enabled: bool = False       # 预留总开关(M0 手动路由不看它;M1+ 执行相关用)
    agent_max_tables: int = 5         # 接地时最多取几张相关表作 NL2SQL 上下文
    agent_sql_row_limit: int = 1000   # 建议注入的 LIMIT(M0 写进 prompt/校验;M1 执行时强制注入 + 行数上限)
    agent_max_steps: int = 6          # agent(ReAct)模式单次最多几轮工具调用(护栏)
    agent_max_sql_runs: int = 3       # agent 循环内最多执行几次 SQL(护栏:防反复烧算力)
    # M1 只读执行(见 §5 护栏)。默认全关,开了才可能真跑 SQL;跑什么由 validate 白名单卡死
    agent_execute_enabled: bool = False   # 只读执行总开关(默认关,防误触真实数仓)
    agent_sql_timeout_s: int = 30         # 单条 SQL 执行超时(秒),超时中止
    agent_sql_engine: str = "PRESTO"      # OneSQL 引擎:交互式默认 Presto(大数据量再切 SPARK)

    # ── 可观测:OpenTelemetry 分布式追踪(默认关;开了才埋点/导出)──
    otel_enabled: bool = False               # 总开关。关 → 全程 no-op,对现状零影响
    otel_service_name: str = "bi-wiki"        # trace 里的 service.name
    otel_exporter_endpoint: str = ""          # OTLP 端点,如 http://localhost:4317;空=控制台导出(dev)
    otel_capture_content: bool = False       # ⚠️ 是否把 prompt/响应预览写进 span;默认关(合规)

    # ── 自动 ingest(上传即自动触发,移植自 llm_wiki source-watch 的过滤判定)──
    auto_ingest_default: bool = False   # 项目未显式设置 auto_ingest 时的默认值
    auto_ingest_include_exts: list[str] = [
        "md", "mdx", "txt", "pdf", "doc", "docx", "pptx", "xls", "xlsx",
        "odt", "odp", "ods", "rtf", "html", "htm", "csv", "json",
    ]
    auto_ingest_exclude_exts: list[str] = [
        "tmp", "temp", "bak", "swp", "part", "partial", "crdownload",
        "exe", "dll", "so", "dylib", "bin", "iso", "dmg",
    ]

    auto_ingest_exclude_globs: list[str] = ["~$*", ".~lock.*#", "*.draft.*", "draft-*", "*.private.*"]
    auto_ingest_max_file_size_mb: int = 100

    # ── 定时导入(扫对象存储前缀)──
    scheduled_import_enabled: bool = True        # 全局开关
    scheduled_import_check_interval_s: int = 60  # 扫描循环唤醒频率(秒)
    # 扫描源存储后端(可与主存储不同):空=用主 storage_backend;"s3"=扫 S3,"local"=扫本地。
    # 扫到的新文件会被复制进主存储后再 ingest。
    scan_storage_backend: str = ""
    # 扫描源为 local 时,要扫描的本地目录(外部文件夹);空=用主 storage_root。
    scan_storage_root: str = ""

    # ── 认证(M10)──
    # auth_mode: "dev"(本地固定用户,不破坏现状)| "moa"(Moonton SSO,校验 X-MOA-Token)
    auth_mode: str = "moa"
    moa_base_url: str = "https://login.moa.moonton.net"
    moa_project_id: int = 1564          # 你的 MOA 项目 ID(对应前端 MOA_ID)
    dev_user_uid: str = "dev"        # dev 模式下的固定用户
    dev_user_name: str = "本地开发者"

    # ── 热加载 step(运行时改 step 代码免整体重启;在途请求 drain 到旧逻辑,新请求走新代码)──
    admin_uids: list[str] = []                 # 允许调用 /admin 接口的 uid 白名单(空 = 禁止所有人)
    hot_reload_enabled: bool = True            # 是否开放 POST /admin/steps/reload 接口
    hot_reload_watch: bool = False             # 是否开启文件保存自动重载(轮询 steps/ 目录的 mtime)
    hot_reload_watch_interval_s: float = 2.0   # 自动重载的轮询间隔(秒)

    # ── 配额(M10-4,按用户 owner_uid 计量;默认较宽松,不阻断现有使用)──
    quota_max_projects: int = 50
    quota_max_pages: int = 100000
    quota_max_storage_mb: int = 15000
    quota_max_llm_chars: int = 500_000_000   # LLM 用量近似(分析+生成的字符数累计)


@lru_cache
def get_settings() -> Settings:
    """全局配置单例。lru_cache 保证整个进程只解析一次环境。"""
    return Settings()
