## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-21 - [DoS via Python eval()]
**Vulnerability:** The `calculator` tool used Python's `eval()` function with a character whitelist that still allowed exponentiation (`**`). This enabled attackers to submit expressions like `9**9**9`, causing exponential blowup and freezing the backend process (Denial of Service).
**Learning:** Whitelisting characters is insufficient if the allowed operations (like exponentiation) can be computationally expensive. Even with restricted characters, logic bombs are possible.
**Prevention:** Explicitly block dangerous operators (`**`) and enforce strict input length limits to prevent resource exhaustion. Use a specialized math parser instead of `eval()` where possible.
