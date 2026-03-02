## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.
## 2025-03-02 - [CRITICAL] Calculator eval() DoS Vulnerability
**Vulnerability:** A Denial of Service (DoS) vulnerability existed in the `_calculator` tool where user input was passed directly to Python's `eval()` function, even though characters were restricted to a whitelist (numbers and basic math operators).
**Learning:** `eval()` is vulnerable to DoS even with a character whitelist. Specifically, an attacker could supply expressions like `9**9**9` (exponentiation) or very long strings (e.g., repeating operators like `1+1+1...`), tying up CPU and memory resources indefinitely.
**Prevention:** To prevent DoS when using `eval()` for math evaluation, in addition to whitelisting characters, block exponentiation operators (`**`) and enforce strict limits on the input string length (e.g., 300 characters).
