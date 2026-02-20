## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-20 - [Unrestricted Calculator DoS]
**Vulnerability:** The calculator tool used `eval()` with a character whitelist but allowed exponentiation (`**`) and unlimited input length, enabling Denial of Service via CPU exhaustion (e.g., `9**9**9...`).
**Learning:** Character whitelisting alone is insufficient for security when `eval()` is used; specific operations like exponentiation can still be dangerous even with safe characters.
**Prevention:** When using `eval()` (even with whitelists), explicitly block dangerous operators like `**` and enforce strict length limits, or prefer safer alternatives like `ast.literal_eval` or dedicated math parsing libraries.
