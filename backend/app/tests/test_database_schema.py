from sqlalchemy import inspect
from app.models import Simulation, AgentExecutionLog

def test_db_indexes_exist(db):
    engine = db.get_bind()
    inspector = inspect(engine)

    # Check Simulation indexes
    indexes = inspector.get_indexes('simulations')
    print(f"Simulation Indexes: {indexes}")
    # Verify index on owner_id exists
    owner_id_index = next((i for i in indexes if 'owner_id' in i['column_names']), None)
    assert owner_id_index is not None, "Index on Simulation.owner_id is missing"

    # Check AgentExecutionLog indexes
    indexes = inspector.get_indexes('agent_execution_logs')
    print(f"AgentExecutionLog Indexes: {indexes}")

    sim_id_index = next((i for i in indexes if 'simulation_id' in i['column_names']), None)
    assert sim_id_index is not None, "Index on AgentExecutionLog.simulation_id is missing"

    session_id_index = next((i for i in indexes if 'session_id' in i['column_names']), None)
    assert session_id_index is not None, "Index on AgentExecutionLog.session_id is missing"
