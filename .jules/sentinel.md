## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-03 - [Unrestricted Calculator Tool]
**Vulnerability:** The calculator tool used `eval()` with a restricted character set but allowed exponentiation (`**`) and unlimited input length.
**Learning:** Even with a character whitelist, `eval()` can be dangerous if the whitelist allows operators that can cause resource exhaustion (like `**` for massive numbers). Simple length checks are also critical to prevent DoS.
**Prevention:** Always implement strict length limits and block dangerous operators (like `**`) when evaluating user-provided mathematical expressions, or use a specialized math parser library instead of `eval()`.
