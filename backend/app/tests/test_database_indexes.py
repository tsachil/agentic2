import pytest
from sqlalchemy import inspect
from app import models

def test_agent_execution_log_indexes(db):
    """
    Verify that AgentExecutionLog table has indexes on frequently queried/sorted fields:
    - session_id
    - simulation_id
    - created_at
    """
    inspector = inspect(db.get_bind())
    indexes = inspector.get_indexes('agent_execution_logs')
    indexed_columns = [col for idx in indexes for col in idx['column_names']]

    assert 'session_id' in indexed_columns, "Missing index on 'session_id' in 'agent_execution_logs'"
    assert 'simulation_id' in indexed_columns, "Missing index on 'simulation_id' in 'agent_execution_logs'"
    assert 'created_at' in indexed_columns, "Missing index on 'created_at' in 'agent_execution_logs'"
