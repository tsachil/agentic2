import pytest
from sqlalchemy import create_engine, inspect
from app.models import Base, AgentExecutionLog

def test_agent_execution_log_indexes():
    # Use in-memory DB for this test
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)

    inspector = inspect(engine)
    indexes = inspector.get_indexes(AgentExecutionLog.__tablename__)

    indexed_columns = set()
    for idx in indexes:
        # Check column names in the index
        for col_name in idx["column_names"]:
            indexed_columns.add(col_name)

    required_indexes = ["session_id", "simulation_id", "created_at"]
    missing = [col for col in required_indexes if col not in indexed_columns]

    assert not missing, f"Missing indexes on: {missing}"
