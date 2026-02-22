## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-03-01 - [Python eval() DoS via Exponentiation]
**Vulnerability:** The calculator tool used `eval()` with a character whitelist but allowed the exponentiation operator (`**`). This enabled attackers to execute expressions like `9**9**9`, causing exponential complexity and CPU exhaustion (Denial of Service).
**Learning:** Even with strict character whitelisting (blocking letters), allowing certain mathematical operators like `**` in `eval()` can still lead to critical vulnerabilities. Python 3.12+ limits integer string conversion length, which mitigates memory exhaustion from huge results, but does not prevent CPU exhaustion during the calculation itself.
**Prevention:** Explicitly block `**` in user-provided math expressions or use a safe math parser library instead of `eval()`. Enforce strict input length limits.
