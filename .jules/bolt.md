## 2024-05-24 - Database Indexing on Logs

**Learning:** Large tables like `AgentExecutionLog` (audit trails) suffer significant performance degradation on filtering/sorting queries (e.g., `session_id`, `created_at`) without explicit indexes. SQLAlchemy `ForeignKey` does *not* create indexes automatically.
**Evidence:**
- Unindexed Query (100k rows): ~25.4ms
- Indexed Query (100k rows): ~6.8ms
- Speedup: ~3.7x (and O(log n) vs O(n) scaling)
**Action:** Always verify indexes on ForeignKeys used for filtering and DateTime columns used for sorting in high-growth tables.
