## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-02-03 - [Unsafe Calculator Evaluation]
**Vulnerability:** The calculator tool used Python's `eval()` function, which, despite having a character whitelist, allowed exponential complexity (`**`) leading to Denial of Service (DoS) and potentially other injection vectors if the filter was bypassed.
**Learning:** `eval()` should never be used for evaluating user input, even with restrictions. Character whitelisting is fragile and difficult to get right.
**Prevention:** Use `ast.parse` and a recursive AST walker to whitelist only safe operations (arithmetic) and types (numbers). Explicitly block dangerous operations like exponentiation (`**`) to prevent resource exhaustion.
