import pytest
from app import models
from fastapi.testclient import TestClient

def test_get_tool_logs_authorization(client: TestClient, db):
    # Setup - user1 creates tool, user2 creates agent execution log using that tool

    # 1. Create a second user
    other_user = models.User(email="other@example.com", password_hash="hash")
    db.add(other_user)
    db.commit()
    db.refresh(other_user)

    # 2. Create an agent owned by other_user
    agent = models.Agent(name="Other Agent", owner_id=other_user.id)
    db.add(agent)
    db.commit()
    db.refresh(agent)

    # 3. Create a tool (globally available)
    tool = models.Tool(name="test_tool", description="A test tool", type=models.ToolType.BUILTIN)
    db.add(tool)
    db.commit()
    db.refresh(tool)

    # 4. Create an execution log for other_user's agent using the tool
    log = models.AgentExecutionLog(
        agent_id=agent.id,
        prompt_context={"tool_events": [{"tool": "test_tool", "input": {"a": 1}, "output": "2"}]},
        raw_response="",
        thought_process="",
        execution_time_ms=100
    )
    db.add(log)
    db.commit()

    # 5. test_user (from fixture) logs in
    user1 = models.User(email="user1@example.com", password_hash="hash")
    db.add(user1)
    db.commit()
    db.refresh(user1)

    # Hack token for user1 (bypass actual auth endpoint for test simplicity)
    from app.auth import create_access_token
    token = create_access_token(data={"sub": user1.email})

    # 6. user1 requests logs for the tool
    response = client.get(
        f"/tools/{tool.id}/logs",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    logs = response.json()
    assert len(logs) == 0, f"Information Disclosure: User can see other users' agent execution logs: {logs}"
