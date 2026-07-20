"""第一批代码内置 Skill；验证稳定后再迁移到数据库版本管理。"""

from app.services.agent.skills.models import AgentSkill


LOGIN_ACTIVITY_ANALYSIS = AgentSkill(
    id="login_activity_analysis",
    name="登录活跃分析",
    version=1,
    description="分析 DAU、登录次数、活跃角色和区服分布等登录活跃问题。",
    triggers=("登录", "dau", "活跃角色", "登录次数", "区服活跃", "活跃分区"),
    allowed_actions=frozenset({
        "search_tables", "get_table_semantics", "validate_sql", "run_sql", "finalize",
    }),
    tags=("activity", "login", "single-metric"),
    instructions="""
1. 先确认时间范围、时区和必须使用的日期分区，不允许无分区过滤直接查明细。
2. 搜索登录/活跃相关表，并读取目标表语义；不要因为表名相似就直接选择。
3. 从语义模型确认角色唯一键。若角色需由多个字段组合唯一，DAU 必须按组合键去重。
4. 区分事件量（登录次数）与去重角色量（DAU），回答中明确口径。
5. 分区或区服分析必须使用正确维度分组，并按问题要求排序、限制返回行数。
6. 执行开启时先校验再运行；遇到空结果先检查表、日期格式和过滤条件，再修正 SQL。
7. 最终回答给出数字、SQL、时间范围、去重口径和仍存在的限制。
""",
)


BUILTIN_SKILLS = (LOGIN_ACTIVITY_ANALYSIS,)
