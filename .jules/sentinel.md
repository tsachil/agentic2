## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-05-21 - [Unsafe Calculator DoS]
**Vulnerability:** The calculator tool used `eval()` with a character whitelist that still allowed exponentiation (`**`). This enabled Denial of Service (DoS) attacks via resource exhaustion (e.g., `9**9999999`).
**Learning:** Character whitelists for `eval()` are insufficient if they allow operations that can consume excessive resources. Even in restricted environments, operations like exponentiation can be dangerous.
**Prevention:** Explicitly block dangerous operators (like `**`) and enforce strict input length limits when using `eval()` for simple math, or prefer safer alternatives like `ast.literal_eval` or dedicated expression parsers.
