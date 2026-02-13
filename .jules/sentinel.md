## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-04 - [Calculator DoS via Exponentiation]
**Vulnerability:** The backend calculator tool used `eval()` with a character whitelist but did not block exponentiation (`**`) or limit input length, allowing trivial Denial of Service via expressions like `10**100000`.
**Learning:** Whitelisting characters (`0-9`, `+`, `*`, etc.) is insufficient for preventing resource exhaustion in mathematical evaluation. Python's `eval()` can execute computationally expensive operations even with a restricted character set.
**Prevention:** Explicitly block dangerous operators (like `**`) and enforce strict length limits on user input before evaluation. Ideally, use a safe math parser library instead of `eval()`.
