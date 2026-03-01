## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.
## 2025-02-26 - [DoS via Insecure Math Evaluation]
**Vulnerability:** The backend 'calculator' tool in `backend/app/tools_registry.py` uses `eval()` and allows any expression containing arithmetic characters up to any length. This allows DoS via operations like exponentiation `10 ** 100` or parsing excessively long strings `eval("1" * 10000000)`.
**Learning:** Even with character whitelists, `eval()` is dangerous if inputs can dictate memory or CPU heavy operations (like `**`).
**Prevention:** Block specific operators (`**`) and limit the length of inputs significantly to prevent excessive CPU or memory usage.
