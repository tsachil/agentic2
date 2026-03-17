## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-03-17 - [eval() ReDoS/DoS via Expensive Math]
**Vulnerability:** The `calculator` builtin tool utilized Python's `eval()` function to calculate math expressions. While dangerous functions were removed via `{"__builtins__": {}}` and character whitelisting, the function was still vulnerable to CPU exhaustion DoS (e.g. `9**9**9`) and extreme string expansion via exponentiation that freezes the backend process indefinitely.
**Learning:** Character whitelists and removing `__builtins__` in `eval()` are insufficient to prevent Denial of Service. Operations like exponentiation (`**`) compute exponentially large numbers or evaluate continuously, crippling the host process before raising errors.
**Prevention:** Block specific operators like `**` in the evaluated string and strictly limit the length of the string to limit computation complexity and avoid DoS when `eval()` must be used.
