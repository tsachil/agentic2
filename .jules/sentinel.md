## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-03 - [Calculator DoS Vulnerability]
**Vulnerability:** The calculator tool used `eval()` with a character allowlist but failed to block exponentiation (`**`) and lacked input length limits, allowing for Denial of Service (DoS) via high CPU usage (e.g., `9**9**9`) or memory exhaustion.
**Learning:** Even with strict character allowlists, `eval()` remains dangerous if operations with high computational complexity (like exponentiation) are not explicitly restricted.
**Prevention:** Explicitly block dangerous operators (`**`) and enforce strict input length limits (e.g., 300 chars) when using `eval()`, or preferably use a dedicated math parsing library.
