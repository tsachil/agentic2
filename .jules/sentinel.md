## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2024-03-16 - Prevent Denial of Service (DoS) in eval() calculation
**Vulnerability:** The built-in `calculator` tool used `eval()` and restricted characters to numbers and math symbols. However, it allowed `*`, which enabled `**` (exponentiation). By requesting extremely large exponents (e.g., `9**9999999`), an attacker could consume significant CPU resources leading to a Denial of Service, despite Python 3.12's integer string conversion limits. There was also no limit on the expression length.
**Learning:** Character whitelists are insufficient for `eval()` if they permit computationally expensive operators like `**`. Even if the output string is bounded, the intermediate calculation can freeze the event loop or thread.
**Prevention:** Explicitly reject expensive operators like `**` and enforce strict length validation (e.g., `len(expression) <= 100`) on any input passed to mathematical evaluators.
