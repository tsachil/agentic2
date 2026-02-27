
import pytest
from sqlalchemy import create_engine, inspect
from app.models import AgentExecutionLog
from app.database import Base

def test_agent_execution_log_indexes():
    """Verify that required indexes exist on AgentExecutionLog table."""
    # Create in-memory DB and create tables
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    inspector = inspect(engine)
    indexes = inspector.get_indexes("agent_execution_logs")

    found_indexes = set()
    for idx in indexes:
        for col in idx["column_names"]:
            found_indexes.add(col)

    required = ["session_id", "simulation_id", "created_at", "agent_id"]
    missing = [r for r in required if r not in found_indexes]

    assert not missing, f"Missing indexes for columns: {missing}"
