## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2024-05-24 - DoS Vulnerability via `eval()` and Exponentiation
**Vulnerability:** The `_calculator` function allowed mathematical expressions to be evaluated via `eval()`. Even though it had a character whitelist `0123456789+-*/(). `, this whitelist implicitly permitted exponentiation (`**`). This could allow attackers to execute extremely computationally expensive operations (e.g., `9**9**9**9**9`), potentially hanging the process and causing a Denial of Service (DoS) attack, as well as bypassing simple string conversion limits before they are triggered.
**Learning:** Character whitelists alone are insufficient to secure `eval()` if computationally expensive operators are implicitly allowed.
**Prevention:** In addition to strict character whitelists, computationally expensive operations like `**` must be explicitly blocked, and a strict limit on the length of the input expression must be enforced. Alternatively, a safer mathematical evaluator should be used instead of `eval()`.
