## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-06 - [Unsafe Calculator Tool]
**Vulnerability:** The backend 'calculator' tool used `eval()` with only a character whitelist, failing to block exponentiation (`**`) and lacking input length limits. This exposed the application to Denial of Service (DoS) attacks via CPU exhaustion (e.g., `9**9**9`) or memory exhaustion (long strings).
**Learning:** Character whitelists for `eval()` are insufficient if they allow operators that can cause resource exhaustion. Simple mathematical operations can be weaponized if not bounded.
**Prevention:** Always combine `eval()` safeguards with strict input length limits and explicit blocking of dangerous operators like `**` (exponentiation), or prefer using a dedicated math parser library instead of `eval()`.
