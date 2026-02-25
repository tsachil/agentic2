## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2026-03-01 - [Unsafe Eval in Calculator Tool]
**Vulnerability:** The calculator tool used `eval()` with a string-based whitelist (`0-9`, `+`, `-`, `*`, `/`) to evaluate mathematical expressions. While the whitelist mitigated immediate RCE, `eval()` remains fundamentally unsafe and prone to bypasses or future regressions if the whitelist is relaxed.
**Learning:** String-based whitelisting is fragile for security boundaries. Python's `ast` module provides a structural way to parse and validate code without executing it.
**Prevention:** Replace `eval()` with `ast.parse(mode='eval')` and recursively traverse the AST, only allowing specific node types (e.g., `ast.BinOp`, `ast.Constant`) and operators. This guarantees that no function calls, attribute access, or other executable logic can be run.
