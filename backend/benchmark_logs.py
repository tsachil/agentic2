import sys
import os
import time
import uuid
import random
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker

# Add backend to path so we can import app.models
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.models import Base, AgentExecutionLog, Agent, User
from app.database import DATABASE_URL

# Override DATABASE_URL to use a local file for benchmarking
# We use a file-based SQLite db to persist data and measure query performance accurately
BENCHMARK_DB_URL = "sqlite:///benchmark.db"

def setup_db():
    if os.path.exists("benchmark.db"):
        os.remove("benchmark.db")

    engine = create_engine(BENCHMARK_DB_URL)
    Base.metadata.create_all(bind=engine)
    return sessionmaker(autocommit=False, autoflush=False, bind=engine)()

def populate_data(db, num_logs=100000):
    print(f"Populating database with {num_logs} logs...")

    # Create a user and an agent
    user = User(email="bench@test.com", password_hash="hash", full_name="Bench User")
    db.add(user)
    db.commit()

    agent = Agent(owner_id=user.id, name="Bench Agent", purpose="Benchmark")
    db.add(agent)
    db.commit()

    agent_id = agent.id

    # Pre-generate some session and simulation IDs
    session_ids = [str(uuid.uuid4()) for _ in range(50)]
    simulation_ids = [str(uuid.uuid4()) for _ in range(20)]

    logs = []
    for i in range(num_logs):
        log = AgentExecutionLog(
            agent_id=agent_id,
            session_id=random.choice(session_ids) if random.random() > 0.5 else None,
            simulation_id=random.choice(simulation_ids) if random.random() > 0.5 else None,
            prompt_context={"test": "data"},
            raw_response="Response data",
            thought_process="Thinking...",
            execution_time_ms=random.randint(10, 1000)
        )
        logs.append(log)

        if len(logs) >= 1000:
            db.bulk_save_objects(logs)
            db.commit()
            logs = []

    if logs:
        db.bulk_save_objects(logs)
        db.commit()

    print("Database populated.")
    return user.id, session_ids

def run_benchmark(db, user_id, session_ids):
    print("Running benchmark...")
    start_time = time.time()

    iterations = 100
    for _ in range(iterations):
        target_session = random.choice(session_ids)
        # Replicate the actual query logic from logs.py
        # query = db.query(models.AgentExecutionLog)
        # query = query.join(models.Agent).filter(models.Agent.owner_id == current_user.id)
        # if session_id: query = query.filter(models.AgentExecutionLog.session_id == session_id)
        # logs = query.order_by(models.AgentExecutionLog.created_at.desc()).limit(limit).all()

        query = db.query(AgentExecutionLog).join(Agent).filter(
            Agent.owner_id == user_id
        ).filter(
            AgentExecutionLog.session_id == target_session
        ).order_by(AgentExecutionLog.created_at.desc()).limit(50)

        results = query.all()

    end_time = time.time()
    total_time = end_time - start_time
    avg_time = total_time / iterations
    print(f"Total time for {iterations} queries: {total_time:.4f}s")
    print(f"Average query time: {avg_time:.6f}s")
    return avg_time

if __name__ == "__main__":
    db = setup_db()
    try:
        user_id, session_ids = populate_data(db)
        run_benchmark(db, user_id, session_ids)
    finally:
        db.close()
        if os.path.exists("benchmark.db"):
            os.remove("benchmark.db")
