## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.
## 2025-03-07 - [CRITICAL] Fix Server-Side Request Forgery in Tool Execution
**Vulnerability:** The API tool configuration used `httpx.AsyncClient()` to hit a dynamic URL parameter provided by users. A malicious user could provide a URL like `http://localhost`, `169.254.169.254`, or any private IP, tricking the backend into making network requests and exposing internal infrastructure.
**Learning:** `httpx` and `requests` will execute requests to any URL. URL configurations provided by users and executed by the backend must have resolved IP validation (checking `socket.gethostbyname` against `ipaddress`) before issuing the HTTP request to prevent SSRF vulnerabilities.
**Prevention:** Apply the `_is_safe_url` helper function for all user-provided endpoints and reject URLs mapping to internal or loopback IP addresses.
