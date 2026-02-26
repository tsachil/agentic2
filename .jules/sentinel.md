## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-04 - [Python Integer DoS via eval]
**Vulnerability:** A simple `eval()` calculator tool with a character whitelist `"0123456789+-*/(). "` allowed `**` (exponentiation), enabling a CPU Denial of Service via expressions like `9**9999999`. While Python 3.12 limits string conversion length to prevent memory DoS on output, the computation itself still consumes excessive CPU.
**Learning:** Character whitelists alone are insufficient for `eval` security if they permit operators with high computational complexity (like `**`). The default `sys.set_int_max_str_digits` only protects against output serialization, not the calculation itself.
**Prevention:** Explicitly block `**` in mathematical evaluators, enforce input length limits, and prefer using safe evaluation libraries (like `asteval` or `simpleeval`) over `eval()`.
