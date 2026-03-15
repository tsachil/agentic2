## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-03-15 - [eval() DoS via Exponentiation]
**Vulnerability:** The `_calculator` tool used `eval()` with a character whitelist that allowed the `*` character. This exposed a Denial of Service (DoS) vulnerability where an attacker could execute computationally expensive operations like `9**9**9`, causing the service to hang and consume excessive CPU resources.
**Learning:** Character whitelists alone are insufficient to secure `eval()` for mathematical expressions. The `**` operator in Python can quickly lead to resource exhaustion if not explicitly blocked or rate-limited.
**Prevention:** Explicitly block dangerous operations like `**` and enforce strict length limits on expressions evaluated via `eval()`. A dedicated math parser (like `ast.literal_eval` or a specialized library) should ideally be used instead.
