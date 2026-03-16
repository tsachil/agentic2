## 2026-01-30 - N+1 Query in Simulation List
**Learning:** The `get_simulations` endpoint was suffering from a classic N+1 query problem because the `SimulationResponse` Pydantic model includes a list of messages, but the SQLAlchemy query for `Simulation` was not eagerly loading them. This resulted in a separate query for each simulation to fetch its messages, causing poor performance as the number of simulations grew.
**Action:** Used `subqueryload` in the SQLAlchemy query to fetch all related messages in a single additional query, reducing the complexity from O(N) to O(1) database round trips. Always check Pydantic models for nested relationships and ensure corresponding eager loading is implemented in the query.

## 2026-02-03 - Missing Indexes on Foreign Keys
**Learning:** Foreign keys in SQLAlchemy models do not automatically create indexes in many databases (like Postgres). Missing indexes on `ChatMessage.session_id` caused O(N) full table scans when fetching chat history, which is a critical path operation.
**Action:** Always explicitly set `index=True` on foreign key columns in SQLAlchemy models that are frequently used for filtering or joining (e.g., `session_id`, `user_id`, `agent_id`).

## 2026-03-05 - Missing Indexes on Large Filtering/Sorting Columns in AgentExecutionLog
**Learning:** Time-based sorting and filtering operations on large database tables can become severe bottlenecks if columns are unindexed. In SQLAlchemy, `ForeignKey` columns do not automatically create indexes. Benchmarking `AgentExecutionLog` queries on SQLite with 100,000 rows showed a ~3.7x performance improvement (25ms to 7ms) after indexing `session_id`, `simulation_id`, and `created_at`. Smaller datasets process too quickly to effectively benchmark indexed vs. unindexed lookups.
**Action:** Always explicitly set `index=True` on both foreign key columns (like `session_id`, `simulation_id`) and time-based sorting columns (like `created_at`) when querying multi-user data or logs that can grow large.
