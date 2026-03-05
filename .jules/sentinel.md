## 2025-03-05 - Fix Information Disclosure in get_tool_logs
**Vulnerability:** Information Disclosure vulnerability in `/tools/{tool_id}/logs` API endpoint allowed any authenticated user to fetch tool execution logs of agents belonging to any user without filtering.
**Learning:** Returning logs from a shared `AgentExecutionLog` table without filtering on an ownership link exposes private execution history (prompts, arguments, tool calls) to other users.
**Prevention:** Always verify object ownership directly or through related models (e.g. `AgentExecutionLog` -> `Agent.owner_id`) when returning resources from list endpoints.
