## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2025-02-27 - [CRITICAL] DoS via Python eval() Exponentiation
**Vulnerability:** The `calculator` tool used `eval()` with character whitelisting (`"0123456789+-*/(). "`). Because `*` was allowed, `**` was implicitly allowed. This enabled exponentiation, allowing attackers to compute massive numbers (e.g. `9**99999`) causing Denial of Service (CPU/Memory exhaustion) or triggering Python's string-to-int conversion limits. The tool also lacked length limits.
**Learning:** Character whitelisting is not sufficient to secure `eval()`. Computationally expensive operations must be explicitly blocked, and strict length limits are necessary to prevent resource exhaustion attacks.
**Prevention:** Always enforce strict length limits on expressions evaluated by `eval()`. Explicitly reject known dangerous operations like `**`. Consider using safer abstract syntax tree (AST) evaluators instead of Python's raw `eval()` in production.
