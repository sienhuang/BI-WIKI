"""BI Agent Skill 注册与确定性路由。"""

from app.services.agent.skills import get_skill_registry


def test_skill_registry_lists_and_routes_login_skill():
    registry = get_skill_registry()
    skills = registry.list()
    assert [skill.id for skill in skills] == ["login_activity_analysis"]
    assert registry.match("2024-06-10 的登录 DAU 是多少") is skills[0]
    assert registry.match("帮我分析区服活跃分布") is skills[0]
    assert registry.match("查询商品价格") is None
    assert registry.resolve("none", "登录 DAU") is None
    assert registry.resolve("login_activity_analysis", "任意问题") is skills[0]
