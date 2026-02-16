## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-03 - [Unrestricted Math Eval DoS]
**Vulnerability:** The calculator tool used `eval()` with a character whitelist that permitted exponentiation (`**`), enabling trivial Denial of Service via resource exhaustion (e.g., `9**9**9**9`).
**Learning:** Character whitelisting is insufficient for `eval()` security if the allowed characters can form resource-intensive operations. `eval()` should be avoided entirely for math; use an expression parser instead.
**Prevention:** Block dangerous operators (like `**`) explicitly and enforce strict length limits on inputs if `eval()` must be used.
