## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-18 - [Unrestricted Calculator Execution]
**Vulnerability:** The calculator tool used `eval()` with a character whitelist but failed to block exponentiation (`**`) or limit input length, allowing potential Denial of Service (DoS) attacks.
**Learning:** Character whitelisting alone is insufficient for `eval()`. Mathematical operations like exponentiation can consume excessive resources even with safe characters.
**Prevention:** Implement strict length limits and explicitly block dangerous operators (like `**`) when using `eval()`, or prefer safer alternatives like `simpleeval`.
