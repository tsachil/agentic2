## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-03 - [Unbounded Eval in Calculator]
**Vulnerability:** The calculator tool used `eval()` with only a character whitelist, allowing Denial of Service (DoS) via large exponentiation (`**`) or excessively long input strings.
**Learning:** Even with strict character whitelisting, `eval()` remains dangerous for resource exhaustion attacks if operations like exponentiation or input length are not explicitly bounded.
**Prevention:** Explicitly block dangerous operators (like `**`) and enforce strict input length limits when using `eval()` for mathematical expressions, or prefer safer libraries like `numexpr` or `sympify`.
