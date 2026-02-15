## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-05-21 - [Unsafe Math Evaluation]
**Vulnerability:** The calculator tool used `eval()` with a character whitelist that permitted `*`, enabling `**` (exponentiation). This allowed denial-of-service (DoS) attacks via exponential blowup (e.g., `9**9**9`).
**Learning:** Whitelisting characters for `eval()` is error-prone. Even seemingly safe characters like `*` can be combined to form dangerous operators like `**` or massive expansions.
**Prevention:** Explicitly block dangerous operators (like `**`) and enforce strict length limits on inputs when using `eval()`, or preferably use a dedicated math parsing library like `simpleeval`.
