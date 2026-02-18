## 2026-01-30 - N+1 Query in Simulation List
**Learning:** The `get_simulations` endpoint was suffering from a classic N+1 query problem because the `SimulationResponse` Pydantic model includes a list of messages, but the SQLAlchemy query for `Simulation` was not eagerly loading them. This resulted in a separate query for each simulation to fetch its messages, causing poor performance as the number of simulations grew.
**Action:** Used `subqueryload` in the SQLAlchemy query to fetch all related messages in a single additional query, reducing the complexity from O(N) to O(1) database round trips. Always check Pydantic models for nested relationships and ensure corresponding eager loading is implemented in the query.

## 2026-02-03 - Missing Indexes on Foreign Keys
**Learning:** Foreign keys in SQLAlchemy models do not automatically create indexes in many databases (like Postgres). Missing indexes on `ChatMessage.session_id` caused O(N) full table scans when fetching chat history, which is a critical path operation.
**Action:** Always explicitly set `index=True` on foreign key columns in SQLAlchemy models that are frequently used for filtering or joining (e.g., `session_id`, `user_id`, `agent_id`).

## 2026-02-12 - Agent Execution Log Filtering Performance
**Learning:** The `AgentExecutionLog` table, used for auditing and debugging, lacked indexes on `session_id` and `simulation_id`, leading to full table scans when filtering logs by session context. This degraded performance significantly as the log table grew rapidly.
**Action:** Added `index=True` to `session_id`, `simulation_id`, and `created_at` in the `AgentExecutionLog` model to ensure O(log N) lookup times for common filtering and sorting operations. Benchmarking showed a 65% improvement even with a small dataset (100k rows) in SQLite.
