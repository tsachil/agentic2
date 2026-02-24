from sqlalchemy import inspect
from app.models import AgentExecutionLog

def test_agent_execution_log_indexes(db):
    """
    Verify that AgentExecutionLog table has indexes on session_id, simulation_id, and created_at.
    These indexes are crucial for query performance.
    """
    inspector = inspect(db.get_bind())
    indexes = inspector.get_indexes("agent_execution_logs")

    # Extract column names for each index
    indexed_columns = [idx["column_names"] for idx in indexes]

    # Check for session_id index
    assert ["session_id"] in indexed_columns, "Index on session_id is missing"

    # Check for simulation_id index
    assert ["simulation_id"] in indexed_columns, "Index on simulation_id is missing"

    # Check for created_at index
    assert ["created_at"] in indexed_columns, "Index on created_at is missing"

    # Check for agent_id index (it was already there, but good to check)
    assert ["agent_id"] in indexed_columns, "Index on agent_id is missing"
