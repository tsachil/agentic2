import pytest
from app.models import Agent, Tool, User
from httpx import AsyncClient
import time
from sqlalchemy import event
from sqlalchemy.engine import Engine

@pytest.fixture
def auth_token(client):
    client.post("/auth/register", json={"email": "agent_perf@example.com", "password": "pass", "full_name": "Perf User"})
    res = client.post("/auth/token", data={"username": "agent_perf@example.com", "password": "pass"})
    return res.json()["access_token"]

def test_read_agents_n_plus_one(client, auth_token, db):
    user = db.query(User).filter(User.email == "agent_perf@example.com").first()

    tools = []
    for i in range(5):
        tool = Tool(name=f"perf_tool_{i}", description="Test Tool")
        db.add(tool)
        tools.append(tool)
    db.commit()

    for i in range(50):
        agent = Agent(name=f"Perf Agent {i}", owner_id=user.id)
        for tool in tools:
            agent.tools.append(tool)
        db.add(agent)
    db.commit()

    query_count = 0
    @event.listens_for(db.bind, "before_cursor_execute")
    def receive_before_cursor_execute(conn, cursor, statement, parameters, context, executemany):
        nonlocal query_count
        query_count += 1

    start_time = time.time()
    res = client.get("/agents/?limit=50", headers={"Authorization": f"Bearer {auth_token}"})
    duration = time.time() - start_time

    event.remove(db.bind, "before_cursor_execute", receive_before_cursor_execute)

    print(f"\nTime to fetch 50 agents with tools: {duration:.4f}s")
    print(f"Number of queries executed: {query_count}")
    assert res.status_code == 200
    assert len(res.json()) == 50
    assert len(res.json()[0]["tools"]) == 5

    # Check for N+1 query overhead: 1 query for user, 1 query for agents, then N queries for tools.
    # Expecting:
    # 1. Fetch user (from current_user dependency)
    # 2. Fetch agents
    # 3. 50 separate queries to fetch tools for each agent (because of lazy loading)

    # Note: If no N+1, it should be significantly lower (e.g. 2-3 queries)
    # If N+1, it will be around 52.
