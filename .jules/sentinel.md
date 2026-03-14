## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-03 - [eval() DoS via Math Operators]
**Vulnerability:** A `_calculator` tool used `eval()` with a character whitelist (`0-9+-*/().`), seemingly protecting against arbitrary code execution, but still allowed Denial of Service (DoS) attacks via computationally expensive operations like exponentiation (e.g., `9**9**9`).
**Learning:** When using `eval()` for mathematical expressions, character whitelists are insufficient to prevent Denial of Service (DoS) attacks; computationally expensive operations like exponentiation (`**`) must be explicitly blocked and strict length limits enforced.
**Prevention:** Always restrict input length and explicitly reject potentially dangerous operator combinations, even within a restricted character set.
