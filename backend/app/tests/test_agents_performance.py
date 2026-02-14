import pytest
from app import models, auth
from sqlalchemy import event
from app.tests.conftest import engine

def create_user_and_token(client, db):
    email = "test@example.com"
    password = "password"
    hashed_password = auth.get_password_hash(password)
    user = models.User(email=email, password_hash=hashed_password, full_name="Test User")
    db.add(user)
    db.commit()
    db.refresh(user)

    response = client.post("/auth/token", data={"username": email, "password": password})
    return response.json()["access_token"]

def test_read_agents_n_plus_one(client, db):
    # 1. Create User and get token
    token = create_user_and_token(client, db)
    headers = {"Authorization": f"Bearer {token}"}

    # Get user id
    user = db.query(models.User).filter(models.User.email == "test@example.com").first()

    # 2. Create Tools
    tools = []
    for i in range(5):
        tool = models.Tool(name=f"tool_{i}", description=f"Tool {i}")
        db.add(tool)
        tools.append(tool)
    db.commit()

    # 3. Create Agents and assign tools
    agent_ids = []
    for i in range(10):
        agent = models.Agent(
            owner_id=user.id,
            name=f"Agent {i}",
            description=f"Description {i}",
            tools=tools  # Assign all 5 tools to each agent
        )
        db.add(agent)
        db.commit()
        db.refresh(agent) # to get ID
        agent_ids.append(agent.id)
    db.commit()

    # 4. Count queries for LIST agents
    query_count = 0

    def before_cursor_execute(conn, cursor, statement, parameters, context, executemany):
        nonlocal query_count
        query_count += 1

    event.listen(engine, "before_cursor_execute", before_cursor_execute)

    try:
        response = client.get("/agents/", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 10
        for agent in data:
            assert len(agent["tools"]) == 5

        print(f"Total LIST queries: {query_count}")

        # We expect:
        # 1 query for getting current user (auth dependency)
        # 1 query for getting agents
        # 1 query for getting tools (batched via subqueryload)
        # Total should be around 3.

        assert query_count <= 4, f"LIST Query count {query_count} is too high, N+1 problem might be present."

    finally:
        event.remove(engine, "before_cursor_execute", before_cursor_execute)

    # 5. Count queries for SINGLE agent
    query_count = 0
    event.listen(engine, "before_cursor_execute", before_cursor_execute)

    try:
        agent_id = agent_ids[0]
        response = client.get(f"/agents/{agent_id}", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data["tools"]) == 5

        print(f"Total SINGLE queries: {query_count}")

        # We expect:
        # 1 query for getting current user (auth dependency)
        # 1 query for getting agent
        # 1 query for getting tools (batched via subqueryload)
        # Total should be around 3.

        assert query_count <= 4, f"SINGLE Query count {query_count} is too high."

    finally:
        event.remove(engine, "before_cursor_execute", before_cursor_execute)
