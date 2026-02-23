import pytest
from sqlalchemy import event
from sqlalchemy.orm import Session
from app import models

def test_read_agents_n_plus_one(client, db: Session):
    # 1. Register User
    client.post("/auth/register", json={"email": "perf@example.com", "password": "pass", "full_name": "Perf User"})
    token_res = client.post("/auth/token", data={"username": "perf@example.com", "password": "pass"})
    token = token_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Get User ID (to verify setup)
    user = db.query(models.User).filter(models.User.email == "perf@example.com").first()
    assert user is not None

    # 3. Create a Tool
    tool = models.Tool(name="Test Tool", description="A test tool")
    db.add(tool)
    db.commit()
    db.refresh(tool)

    # 4. Create N agents linked to this tool
    N_AGENTS = 5
    for i in range(N_AGENTS):
        agent = models.Agent(
            owner_id=user.id,
            name=f"Agent {i}",
            purpose="Testing N+1"
        )
        agent.tools.append(tool)
        db.add(agent)

    db.commit()

    # Clear identity map to force fresh queries
    db.expire_all()

    # 5. Count queries
    query_count = 0

    def count_queries(conn, cursor, statement, parameters, context, executemany):
        nonlocal query_count
        query_count += 1

    # Attach listener to the engine associated with the session
    event.listen(db.bind, "before_cursor_execute", count_queries)

    try:
        # 6. Execute request
        response = client.get("/agents/", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data) == N_AGENTS

        # Verify tools are present (to ensure they were loaded)
        for agent_data in data:
            assert len(agent_data["tools"]) == 1
            assert agent_data["tools"][0]["id"] == tool.id

    finally:
        event.remove(db.bind, "before_cursor_execute", count_queries)

    print(f"Total queries for {N_AGENTS} agents: {query_count}")

    # Expected with N+1: ~7 queries (1 auth + 1 agents + 5 tools)
    # Expected with fix: ~3 queries (1 auth + 1 agents + 1 tools subquery)

    # We expect significant reduction.
    # If N=5, N+1 count was 7. Optimized count is 3.
    assert query_count < 5, f"Expected optimization to reduce queries (queries < 5), but got {query_count}"
