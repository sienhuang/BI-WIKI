"""评估 API:评测集 CRUD、从对话导入、触发运行(校验 + 全流程异步跑完)。"""

from __future__ import annotations

import asyncio

from app.domain.models import Conversation, Message


def fake_llm(reply: str):
    async def _call(config, messages):
        return reply
    return _call


async def test_agent_skills_api(client, project_id):
    pid = str(project_id)
    listed = await client.get(f"/api/v1/projects/{pid}/agent/skills")
    assert listed.status_code == 200
    assert listed.json()[0]["id"] == "login_activity_analysis"
    assert listed.json()[0]["version"] == 1

    invalid = await client.post(
        f"/api/v1/projects/{pid}/agent/ask",
        json={"question": "登录 DAU", "mode": "agent", "skill_id": "missing"},
    )
    assert invalid.status_code == 400


async def test_eval_items_crud(client, project_id):
    pid = str(project_id)
    # 加题
    r = await client.post(f"/api/v1/projects/{pid}/eval/items",
                          json={"question": "拍卖行上架表关键字段?", "reference_answer": "item_id 等"})
    assert r.status_code == 201
    item = r.json()
    assert item["question"].startswith("拍卖行")

    # 列出
    r = await client.get(f"/api/v1/projects/{pid}/eval/items")
    assert r.status_code == 200 and len(r.json()) == 1

    # 改(停用)
    r = await client.put(f"/api/v1/projects/{pid}/eval/items/{item['id']}", json={"enabled": False})
    assert r.status_code == 200 and r.json()["enabled"] is False

    # 删
    r = await client.delete(f"/api/v1/projects/{pid}/eval/items/{item['id']}")
    assert r.status_code == 204
    r = await client.get(f"/api/v1/projects/{pid}/eval/items")
    assert r.json() == []


async def test_eval_agent_chain_item_crud(client, project_id):
    pid = str(project_id)
    r = await client.post(
        f"/api/v1/projects/{pid}/eval/items",
        json={
            "question": "生成登录 DAU SQL",
            "target": "agent_chain",
            "agent_execute": True,
            "criteria": {"required_sql_terms": ["roleid", "zoneid"]},
        },
    )
    assert r.status_code == 201
    item = r.json()
    assert item["target"] == "agent_chain"
    assert item["agent_execute"] is True
    assert item["criteria"]["required_sql_terms"] == ["roleid", "zoneid"]

    r = await client.put(
        f"/api/v1/projects/{pid}/eval/items/{item['id']}",
        json={"agent_execute": False},
    )
    assert r.status_code == 200
    assert r.json()["target"] == "agent_chain"
    assert r.json()["agent_execute"] is False

    loop = await client.put(
        f"/api/v1/projects/{pid}/eval/items/{item['id']}",
        json={"target": "agent_loop"},
    )
    assert loop.status_code == 200
    assert loop.json()["target"] == "agent_loop"

    invalid = await client.post(
        f"/api/v1/projects/{pid}/eval/items",
        json={"question": "Q", "target": "unknown"},
    )
    assert invalid.status_code == 422
    invalid_criteria = await client.post(
        f"/api/v1/projects/{pid}/eval/items",
        json={"question": "Q", "target": "agent_chain", "criteria": {"expected_result": []}},
    )
    assert invalid_criteria.status_code == 422


async def test_import_from_chat(client, app, project_id):
    pid = str(project_id)
    repo = app.state.repo
    conv = await repo.create_conversation(Conversation(project_id=project_id, title="t"))
    await repo.add_message(Message(conversation_id=conv.id, role="user", content="什么是 ODS 层?"))
    await repo.add_message(Message(conversation_id=conv.id, role="assistant", content="ODS 是贴源层"))
    await repo.add_message(Message(conversation_id=conv.id, role="user", content="什么是 ODS 层?"))  # 重复

    r = await client.post(f"/api/v1/projects/{pid}/eval/items/import-from-chat", json={"limit": 20})
    assert r.status_code == 200
    qs = [i["question"] for i in r.json()]
    assert qs == ["什么是 ODS 层?"]  # 去重 + 只取用户消息
    assert r.json()[0]["target"] == "chat"
    assert r.json()[0]["agent_execute"] is False


async def test_import_from_chat_with_agent_target(client, app, project_id):
    pid = str(project_id)
    repo = app.state.repo
    conv = await repo.create_conversation(Conversation(project_id=project_id, title="agent"))
    await repo.add_message(Message(
        conversation_id=conv.id, role="user", content="分析昨天的登录 DAU",
    ))

    r = await client.post(
        f"/api/v1/projects/{pid}/eval/items/import-from-chat",
        json={"limit": 20, "target": "agent_loop", "agent_execute": True},
    )
    assert r.status_code == 200
    assert len(r.json()) == 1
    assert r.json()[0]["target"] == "agent_loop"
    assert r.json()[0]["agent_execute"] is True


async def test_folders_crud_and_item_assignment(client, project_id):
    pid = str(project_id)
    # 首次列文件夹应自动有「默认」
    r = await client.get(f"/api/v1/projects/{pid}/eval/folders")
    assert r.status_code == 200
    assert any(f["name"] == "默认" for f in r.json())

    # 建文件夹
    r = await client.post(f"/api/v1/projects/{pid}/eval/folders", json={"name": "血缘测试集"})
    assert r.status_code == 201
    fid = r.json()["id"]

    # 题目放进该文件夹
    r = await client.post(f"/api/v1/projects/{pid}/eval/items",
                          json={"question": "血缘怎么算?", "folder_id": fid})
    assert r.status_code == 201 and r.json()["folder_id"] == fid and r.json()["folder_name"] == "血缘测试集"

    # 按文件夹过滤
    r = await client.get(f"/api/v1/projects/{pid}/eval/items?folder_id={fid}")
    assert len(r.json()) == 1

    # 文件夹计数
    r = await client.get(f"/api/v1/projects/{pid}/eval/folders")
    folders = {f["name"]: f for f in r.json()}
    assert folders["血缘测试集"]["item_count"] == 1

    # 删文件夹 → 题目回落到「默认」,不删题
    r = await client.delete(f"/api/v1/projects/{pid}/eval/folders/{fid}")
    assert r.status_code == 204
    r = await client.get(f"/api/v1/projects/{pid}/eval/items")
    assert len(r.json()) == 1 and r.json()[0]["folder_name"] == "默认"


async def test_trigger_run_empty_set_400(client, project_id):
    pid = str(project_id)
    r = await client.post(f"/api/v1/projects/{pid}/eval/runs", json={"note": ""})
    assert r.status_code == 400


async def test_trigger_run_full(client, app, project_id):
    pid = str(project_id)
    # 注入 fake LLM(回答与裁判都走它;裁判按 JSON 解析)
    app.state.llm_complete = fake_llm('{"score": 77, "reason": "尚可"}')
    await client.post(f"/api/v1/projects/{pid}/eval/items", json={"question": "Q1"})

    r = await client.post(f"/api/v1/projects/{pid}/eval/runs", json={"note": "改血缘后"})
    assert r.status_code == 202
    run = r.json()
    assert run["status"] in ("pending", "running", "done")

    # 等后台任务跑完
    tasks = list(app.state.eval_runner._tasks)
    if tasks:
        await asyncio.gather(*tasks, return_exceptions=True)

    r = await client.get(f"/api/v1/projects/{pid}/eval/runs/{run['id']}")
    assert r.status_code == 200
    detail = r.json()
    assert detail["run"]["status"] == "done"
    assert detail["run"]["avg_score"] == 77.0
    assert len(detail["results"]) == 1 and detail["results"][0]["score"] == 77.0
    assert detail["run"]["note"] == "改血缘后"
