## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-04 - [Unrestricted Eval in Calculator]
**Vulnerability:** The `calculator` tool used Python's `eval()` with a character whitelist but failed to block exponentiation (`**`) or limit input length, allowing for trivial Denial of Service (DoS) via CPU exhaustion (e.g., `9**999999`) or memory exhaustion.
**Learning:** Character whitelists are insufficient for `eval()` security if they allow operators that can cause resource exhaustion. Standard math operators like `**` can be dangerous in an uncontrolled environment.
**Prevention:** Explicitly block dangerous operators (like `**`) and enforce strict length limits on inputs passed to `eval()`. Prefer safer alternatives like `ast.literal_eval` or dedicated math parsing libraries where possible.
