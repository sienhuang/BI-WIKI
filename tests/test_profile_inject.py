"""自进化③ 阶段 B:画像注入 system prompt + 用户可纠偏(PATCH)。"""

from __future__ import annotations

from app.config import get_settings
from app.domain.models import Conversation, UserProfile
from app.services.chat import _system_prompt, chat_stream
from app.services.ingest.prompt_registry import PromptRegistry
from app.services.llm.client import config_from_settings
from app.services.profile.profiler import render_profile_block


# ── 渲染函数(纯)──
def test_render_block_active_only_not_tentative():
    p = UserProfile(
        project_id=__import__("uuid").uuid4(), owner_uid="u",
        role="分析师", domains=["留存"], style="简洁",
        tentative={"domains": ["付费候选"], "terms": []},
    )
    block = render_profile_block(p)
    assert "分析师" in block and "留存" in block and "简洁" in block
    assert "付费候选" not in block          # tentative 绝不注入


def test_render_block_empty_when_disabled_or_none():
    assert render_profile_block(None) == ""
    p = UserProfile(project_id=__import__("uuid").uuid4(), owner_uid="u",
                    role="分析师", enabled=False)
    assert render_profile_block(p) == ""     # enabled=False → 不注入


def test_render_block_truncates():
    p = UserProfile(project_id=__import__("uuid").uuid4(), owner_uid="u",
                    role="x" * 1000)
    assert len(render_profile_block(p, max_chars=100)) <= 101   # +省略号


# ── system prompt 注入(需 repo/project 渲染模板)──
async def test_system_prompt_injects_after_kb_rule(repo, project_id):
    prof_text = "- 角色:数据分析师\n- 常问领域:留存"
    sp = await _system_prompt(repo, project_id, "一些知识库内容", prof_text)
    assert "知识库相关内容" in sp             # KB 段在
    assert "用户背景" in sp and "数据分析师" in sp
    # 画像段在 KB 段之后(不凌驾铁律)
    assert sp.index("知识库相关内容") < sp.index("用户背景")


async def test_system_prompt_no_profile_section_when_empty(repo, project_id):
    sp = await _system_prompt(repo, project_id, "内容", "")
    assert "用户背景" not in sp               # 空画像 → 行为同旧


# ── chat_stream 端到端注入(受 profile_inject_enabled 门控)──
async def test_chat_stream_injects_profile_when_enabled(repo, vectors, embedder, project_id):
    conv = await repo.create_conversation(
        Conversation(project_id=project_id, owner_uid="userA")
    )
    await repo.upsert_user_profile(UserProfile(
        project_id=project_id, owner_uid="userA",
        role="数据分析师", domains=["留存"], enabled=True, version=1,
    ))

    captured: dict = {}

    async def fake_stream(config, messages):
        captured["system"] = messages[0].content
        yield "答"

    async def fake_complete(config, messages):   # rewrite 用,避免真打网络
        return ""

    s = get_settings()
    old = s.profile_inject_enabled
    s.profile_inject_enabled = True
    try:
        async for _ in chat_stream(
            repo=repo, vectors=vectors, embedder=embedder,
            llm_config=config_from_settings(), project_id=project_id,
            conversation_id=conv.id, query="留存怎么样",
            llm_stream=fake_stream, llm_complete=fake_complete,
        ):
            pass
    finally:
        s.profile_inject_enabled = old

    assert "用户背景" in captured["system"]
    assert "数据分析师" in captured["system"]


async def test_chat_stream_no_inject_when_disabled(repo, vectors, embedder, project_id):
    conv = await repo.create_conversation(
        Conversation(project_id=project_id, owner_uid="userA")
    )
    await repo.upsert_user_profile(UserProfile(
        project_id=project_id, owner_uid="userA", role="数据分析师", enabled=True,
    ))
    captured: dict = {}

    async def fake_stream(config, messages):
        captured["system"] = messages[0].content
        yield "答"

    async def fake_complete(config, messages):
        return ""

    s = get_settings()
    old = s.profile_inject_enabled
    s.profile_inject_enabled = False           # 默认关
    try:
        async for _ in chat_stream(
            repo=repo, vectors=vectors, embedder=embedder,
            llm_config=config_from_settings(), project_id=project_id,
            conversation_id=conv.id, query="留存怎么样",
            llm_stream=fake_stream, llm_complete=fake_complete,
        ):
            pass
    finally:
        s.profile_inject_enabled = old

    assert "用户背景" not in captured["system"]   # 未开 → 不注入


# ── PATCH 用户可纠偏(走 HTTP,dev 鉴权 + owner=None 项目可访问)──
async def test_patch_profile_edits_and_locks(client, project_id):
    base = f"/api/v1/projects/{project_id}/profile"
    r = await client.patch(
        f"{base}?uid=userA",
        json={"role": "资深DBA", "enabled": False, "locked_fields": ["role"]},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["role"] == "资深DBA" and body["enabled"] is False
    assert body["locked_fields"] == ["role"] and body["updated_by"] == "user"
    assert body["version"] == 1

    got = (await client.get(f"{base}?uid=userA")).json()
    assert got["role"] == "资深DBA" and got["enabled"] is False


async def test_profile_uid_defaults_to_current_user(client, project_id):
    """不传 uid → 用当前登录人(dev 鉴权 principal.uid='dev')。"""
    base = f"/api/v1/projects/{project_id}/profile"
    r = await client.patch(base, json={"role": "我"})     # 无 uid
    assert r.status_code == 200 and r.json()["owner_uid"] == "dev"
    got = (await client.get(base)).json()                 # 无 uid → 同一条
    assert got["owner_uid"] == "dev" and got["role"] == "我"
