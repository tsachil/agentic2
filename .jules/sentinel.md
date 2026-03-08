## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.
## 2026-03-08 - [DoS Vulnerability in Calculator Tool via eval]
**Vulnerability:** The backend `calculator` tool used Python's `eval()` function without length limits or explicit restrictions on operations like exponentiation (`**`), allowing for potential Denial of Service (DoS) attacks by sending large expressions like `9**9**9`.
**Learning:** Even if `eval()` is restricted using `{"__builtins__": {}}` and basic character validation (`0123456789+-*/(). `), missing explicit constraints on length and certain operations (e.g. `**` which relies on `*`) can still leave the application vulnerable to compute/memory exhaustion.
**Prevention:** Always implement strict length limits on inputs and thoroughly validate or block expensive operations when using potentially unsafe evaluation methods.
