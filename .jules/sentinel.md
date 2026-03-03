## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-04 - [Calculator DoS via Exponentiation]
**Vulnerability:** The builtin `calculator` tool used `eval()` with allowed characters that included `*`, which allowed exponentiation (`**`). Attackers could submit inputs like `9**9**9` to trigger denial of service due to excessively long processing times or Python integer limits.
**Learning:** Even with a restricted character set and sandboxed `eval()` (`__builtins__: {}`), some math operations can be computationally expensive enough to cause resource exhaustion.
**Prevention:** Block exponentiation operations (`**`) and strictly enforce length limits on inputs to math evaluators to limit parsing or calculation overhead.
