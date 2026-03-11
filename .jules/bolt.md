## 2026-01-30 - N+1 Query in Simulation List
**Learning:** The `get_simulations` endpoint was suffering from a classic N+1 query problem because the `SimulationResponse` Pydantic model includes a list of messages, but the SQLAlchemy query for `Simulation` was not eagerly loading them. This resulted in a separate query for each simulation to fetch its messages, causing poor performance as the number of simulations grew.
**Action:** Used `subqueryload` in the SQLAlchemy query to fetch all related messages in a single additional query, reducing the complexity from O(N) to O(1) database round trips. Always check Pydantic models for nested relationships and ensure corresponding eager loading is implemented in the query.

## 2026-02-03 - Missing Indexes on Foreign Keys
**Learning:** Foreign keys in SQLAlchemy models do not automatically create indexes in many databases (like Postgres). Missing indexes on `ChatMessage.session_id` caused O(N) full table scans when fetching chat history, which is a critical path operation.
**Action:** Always explicitly set `index=True` on foreign key columns in SQLAlchemy models that are frequently used for filtering or joining (e.g., `session_id`, `user_id`, `agent_id`).

## 2026-03-11 - N+1 Query in Agent List and Details caused by Pydantic serialization
**Learning:** The `read_agents` and `read_agent` endpoints were suffering from an N+1 query problem because the `AgentResponse` Pydantic model includes a list of tools, but the SQLAlchemy query for `Agent` was not eagerly loading them. This resulted in a separate query for each agent's tools when Pydantic serialized the response.
**Action:** Used `subqueryload(models.Agent.tools)` in the SQLAlchemy queries to fetch all related tools in a single additional query. Always check Pydantic models for nested relationships (like `tools: List['ToolResponse']`) and ensure corresponding eager loading is implemented in the query.
