# BI-WIKI 后端深度重构计划（分层架构 + Alembic，绞杀式迁移）

> 状态：待 review。本文档用于逐条评审与分阶段实施，不代表已开工。
> 关联：安全/正确性修复（6 High）为**独立**计划，与本重构互不依赖。

## Context

后端 ~13K LOC，分层大方向正确（domain/infra/services/api），但积累了明显的结构债，code review 已量化：

- **God repository**：`WikiRepository` 接口 56 方法跨 11+ 领域（ISP 违背）；`SqlWikiRepository` 单文件 **1130 行**，`async with self._sf()…begin()` 样板 **53 处**，转换器散落。
- **无迁移工具**：`create_all` + 手写 `ALTER TABLE`（base.py:54-128），SQLite/PG schema 漂移风险，注释自认应上 Alembic。
- **并发样板重复**：4 个 scheduler（eval/refine/glossary/scheduled_import）start/stop/_loop 近乎相同（~60 行）；3 个 runner（ingest/refine/eval）任务追踪近乎相同（~36 行），RefineJobRunner 还缺 `has_capacity()`。
- **启动即上帝函数**：`main.py` lifespan **160 行**、**39 处 app.state 赋值**、**7 处函数内 import**、手工把控关停顺序，无组装根/容器。
- **httpx 每调用新建**：openai_compat/embedding/moa 三处 owns-client，无连接池复用（三者其实已支持 `http_client=` 注入）。
- **循环依赖绕行**：`review_apply.py:71,132` 函数内 `import _index_page`。
- **config 上帝设置**：`Settings` 扁平 **78 字段**，无分组。
- **错误处理不一致**：50 处裸 `HTTPException`，**4 处把 `{e}`/`str(e)` 泄进 detail**，只有 QuotaError 有中央处理器，无共享错误 schema、无 RequestValidationError 处理器；limit/offset 无边界（~7 路由）。
- **死代码**：`ingest/pipeline copy.py`（258 行未引用）、`search/rewrite.py:90-91` 调试 print。
- **测试**：~223 个，偏单测（约 1:8），10 个路由文件无 API 测试。

**用户决策**：深度重构（引入 application/use-case 层、domain events、DI 组装根）；现在就上 Alembic；安全修复（6 High）另计划、本次不掺。

**铁律（贯穿所有阶段）**：`/api/v1` 路径/方法/状态码/响应体不变；78 个 env 变量名不变（用 pydantic-settings alias 保留）；domain models 继续兼作 response schema（不造平行 DTO）；生产仍单一 repo 实现（拆分/门面，不重写、不加新后端）；conftest 策略不变（SQLite+create_all+MemoryVectorStore+FakeEmbedder+DevAuthProvider）；保留 `expire_on_commit=False` 与现有事务边界。**每阶段结束必须 `pytest -q`（223 绿）+ `ruff check .` + `/health` + 一次真实 ingest 冒烟通过。** 每次文件搬迁在原路径留 re-export shim，直到后续阶段删净调用方（绞杀式）。

---

## 目标分层

`domain`(纯) → `application`(用例+事件) → `infra`(适配器) → `api`(传输) → `bootstrap`(组装根)；config 拆到 `app/config/`。

```
app/
  domain/                    # 纯净：不依赖 SQLAlchemy/FastAPI/httpx
    models.py page_types.py  # 不动，继续兼作 response schema
    errors.py                # 新：DomainError 基类 + Conflict/NotFound/Quota
    events.py                # 新：PageUpserted 等领域事件
    ports/                   # 由 repository.py 按聚合拆(ISP)：projects/pages/search/edges/
      chat/sources/quota/jobs/reviews/registry(prompts+recipes)/connections
      __init__.py            #   组合出兼容旧签名的 WikiRepository Protocol
      unit_of_work.py        # 新：UnitOfWork 协议
  application/               # 新层：编排；无 SQL、无 HTTP
    pages/{upsert_page,index_page,restore_revision,delete_page}.py
    reviews/resolve_review.py      # 承接 services/review_apply.py 的编排
    ingest/trigger_ingest.py
    events/{bus.py,handlers.py}    # 进程内 async EventBus + 订阅者
  infra/
    db/{base.py, orm.py, session.py(新 SqlUnitOfWork), migrations/(新 Alembic)}
    repositories/            # god repo 拆分落点
      _converters.py         #   10 个 _*_to_domain 迁此 + 归一化内联转换
      {projects,pages,search,edges,chat,sources,quota,jobs,reviews,registry,connections}_sql.py
      composite.py           #   SqlWikiRepository 门面，委派 11 个子 repo（保持 app.state.repo 形态）
    http/client.py           # 新：共享连接池 httpx.AsyncClient
    storage/ vectors/ logger/  # 不动
  services/                  # 纯算法(chunk/RRF/prompts/…)，与 application 层区分
    concurrency/{base_scheduler.py, base_runner.py}   # 新：模板基类
    llm/ embedding/ search/ ingest/ refine/ eval/ glossary/ graph/ lineage/ auth/  # 主体基本不动
  api/
    deps.py schemas.py routes/   # 路由文件名/路径不变，函数体瘦身为 parse→use-case→return
    errors.py                # 新：共享 ErrorResponse + 处理器
    pagination.py            # 新：带边界的 limit/offset 依赖
  config/                    # 78 扁平字段 → 16 个嵌套子模型（env 名保持扁平）
  bootstrap/{container.py, lifespan.py}   # 组装根
  main.py                    # 仅 create_app()：中间件、异常处理器、include、lifespan
```

命名规约：`services/` = 纯算法（不 import FastAPI）；`application/` = 用例（组合 ports+services+events，绝不持 SQL）。

---

## 阶段（每阶段独立可发布、测试常绿）

### Phase 1 — 地基（零行为变更）
- 删 `services/ingest/pipeline copy.py`；删 `search/rewrite.py:90-91` 的 `print`。
- `api/errors.py`：共享 `ErrorResponse` + `RequestValidationError`/`DomainError` 处理器；把 QuotaError 处理器从 `main.py:215` 移入。修 4 处泄漏点（pages.py:124、pipeline_config.py、admin.py×2、lineage.py×2）→ 内部 `logger` 记 `str(e)`、对外返回通用 detail，**状态码不变**。
- `api/pagination.py`：`Pagination` 依赖，`limit`∈[1,200] 默认 100、`offset`≥0（对现有测试响应不变），套到 ~7 个无界路由。
- `domain/errors.py`：把 `ConflictError`（repository.py）、`QuotaError`（services/quota.py）迁入并留 re-export shim。
- **出口**：223 绿、ruff 净、死文件/ print 清除、畸形请求体返回结构化 JSON（可加 1 条附加测试）。

### Phase 2 — 数据层：UoW + 拆 repo + Alembic（2a→2d，每步后绿）
- **2a** `infra/db/session.py` `SqlUnitOfWork`：`read()`（无 begin）/`write()`（含 begin）两个 helper，与现有两种模式 1:1 对应。**先在 repo_sql.py 原地**替换 53 处样板，不动边界。
- **2b** 10 个 `_*_to_domain` 迁 `infra/repositories/_converters.py`，归一化内联转换（如 `list_edges` ~540-547 手搓 Edge）→ 复用共享转换器；repo_sql.py 处 re-export。
- **2c** 把 `SqlWikiRepository` 切成 11 个按聚合的 SQL 适配器；`composite.py` 用**门面**显式委派重组 `SqlWikiRepository`，方法体逐字搬移。`app.state.repo` 形态不变 → 路由/deps/测试零改动。用 `_: WikiRepository = SqlWikiRepository(...)` 做结构性静态自检。
- **2d** `infra/db/migrations/`：autogenerate 初始 revision，其 upgrade == `create_all` + base.py:54-128 每条 `ALTER … IF NOT EXISTS` 折叠进去。生产跑 `alembic upgrade head`（老库先 `alembic check` 零 diff 后 `alembic stamp head`）；**测试仍走 create_all**（conftest 不动）。
- **出口**：223 绿、ruff 净；全新库 `alembic upgrade head` 与 create_all schema 一致（dump diff / `alembic check`）；`grep "async with self._sf" infra/repositories` → 0。

### Phase 3 — 并发原语
- `services/concurrency/base_scheduler.py` `BaseScheduler`（start/stop/_loop/tick 模板）：4 scheduler 改为子类，只实现 `tick()`。
- `services/concurrency/base_runner.py` `BaseJobRunner`（task 集 + `add_done_callback(discard)` + `active_count`/`has_capacity`）：3 runner 改为子类；RefineJobRunner 经继承补上 `has_capacity()`（行为保持——现无调用方依赖其缺失）。
- 绞杀：构造函数签名与公共方法名保持一致，逐个改、每改一个跑其单测。
- **出口**：223 绿、ruff 净；concurrency/eval_runner/scheduled_import/glossary_scheduler 相关测试绿；落文件冒烟。

### Phase 4 — application / use-case 层
- 从测试最全的 pages 起：`UpsertPageUseCase` 收编 `routes/pages.py:64-100` 的配额校验 + `upsert_page` + `set_page_edges(extract_wikilinks(...))`；`IndexPageUseCase` 收编 :103-125 的 `_index_page` 调用；restore/delete 同理。
- `services/review_apply.py` 编排迁 `application/reviews/resolve_review.py`（`_index_page` 绕行留到 Phase 5）。
- 瘦身 `IngestJobRunner._run`：保留任务机制，把「配额计量 + mark_source_ingested + update_job」委派给用例（脱离 asyncio 可测）。
- 绞杀：路由用 `Depends(get_upsert_page_uc)`（容器构建、挂 app.state）；路由改为委派后才删内联逻辑。`verify_project_access`/`get_principal` 留在 `api/deps.py`。
- **出口**：223 绿、ruff 净；`routes/pages.py` 无业务分支；用例单测脱离 FastAPI 可跑。

### Phase 5 — 领域事件（解耦 review_apply ↔ ingest）
- `application/events/bus.py`：极简进程内 async `EventBus`（await publish、协程 handler、无 broker）。`domain/events.py` `PageUpserted(project_id, page_id, body)`。
- `UpsertPageUseCase`/`ResolveReviewUseCase` 改为 **publish** `PageUpserted` 而非直呼 `_index_page`；`handlers.py` 的 `index_page_handler`（持 vectors+embedder）订阅并向量化 → 消除 `review_apply.py:71,132` 与 `routes/pages.py:119` 三处函数内 import，循环依赖消散（handler 在两者之上）。
- 绞杀：在 `upsert_page`+`set_page_edges` 完成**之后**发布（时序不变）；**同步 await** handler（时机与原内联一致）；best-effort try/except 保持。全部发布方切换后再删旧直呼。
- **出口**：223 绿、ruff 净；`grep "import _index_page" app/` → 0；审阅通过→检索命中冒烟。

### Phase 6 — 组装根 + config 子模型
- `config/`：78 扁平字段拆成 16 个嵌套子模型，每字段用 `validation_alias`/`AliasChoices` 绑定**扁平 env**（复用现有 `s3_access_key` 写法）；再提供扁平属性门面 `Settings`（property 委派子模型），使 `settings.database_url` 等读取方零改动。
- `bootstrap/container.py`：按 engine→UoW→repos(门面)→共享 httpx→services→runners→schedulers→事件总线+handlers→use-cases 构建，显式关停顺序。`bootstrap/lifespan.py` 把 160 行 lifespan 收成 `container.startup(app)/shutdown()`。**容器填充同样的 39 个 `app.state.*` 键**，deps/路由/测试无感。7 处函数内 import 移到容器模块顶部（容器在图顶，无环）。
- `infra/http/client.py`：容器持单个池化 `AsyncClient`，经现有 `http_client=` 注入三个 provider（每调用新建保留为测试兜底）；`config_from_settings()` 容器内解析一次（消除 eager/lazy/direct 不一致）。
- **出口**：223 绿、ruff 净；`main.py` < 60 行；78 键 env 绑定测试；共享 httpx client 测试。

### Phase 7 — 测试加固
- 为 10 个未覆盖路由文件（glossary/evals/jobs/lineage/me/retrieve/usage/refine/pipeline_config/admin）补 API 测试：happy + 1 条错误路径，复用 `client`/`app` fixture。
- `FakeWikiRepository` 实现拆分后的 ports（ISP 后首次可行），驱动 ≥1 个用例测试。
- schema 漂移守卫：`alembic upgrade head` vs `create_all` 一致性测试。
- **出口**：API:unit 比例改善；10 个文件各 ≥1 API 测试；fake repo 已被使用；漂移守卫绿。

---

## 最高风险步骤与降险
1. **拆 56 方法接口(2c)**：组合出的 `WikiRepository` Protocol 签名保持不变；方法体逐字搬移；先做 2a(UoW) 再拆，使搬移前已归一化；靠 `_: WikiRepository = SqlWikiRepository(...)` 静态兜底。
2. **Alembic 对在用 PG(2d)**：从 ORM 元数据生成 baseline；生产 `alembic check` 零 diff 后 `alembic stamp head`（不跑 DDL）；base.py:54-128 每条 ALTER 折进 baseline 使全新库与生产一致；测试仍 create_all。
3. **UoW 替换 53 处(2a)**：`read()/write()` 与现两模式 1:1，不改任何边界；每 ~10 处跑 `test_repo_page`/`test_concurrency`/`test_dedup`（版本/乐观锁）当金丝雀。
4. **事件解耦(5)**：发布时序=原内联，同步 await handler，保留 best-effort；以「检索命中」冒烟验证而非仅看 import 消失。
5. **config 拆分(6)**：加断言 78 个扁平键各自解析进对应子模型；扁平属性门面使本阶段读取方零改动。

## 明确不改
`/api/v1` 契约；78 个 env 名；domain models 兼作 response schema；单一生产 repo（门面而非重写）；conftest 策略与 `expire_on_commit=False` 及事务边界；provider 已有的 `http_client=` 注入口（接线不改签名）。

## 验证（每阶段）
基线：`pytest -q`（223 绿）+ `ruff check .` + `curl /health` + ingest 冒烟（上传→job done→检索命中）。各阶段附加见上面每个「出口」。

## 不在本次范围
安全/正确性 6 High（另计划）；MOA checkToken 服务端身份绑定；embedding 批量化、Milvus filter 转义等 review 中的 MED 项。
