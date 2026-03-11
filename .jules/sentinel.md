## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.

## 2024-05-18 - [SSRF Protection in Async Code]
**Vulnerability:** The API tool execution function (`_execute_api`) fetched URLs blindly, which could be exploited for Server-Side Request Forgery (SSRF) to access local/private networks.
**Learning:** In async environments (like FastAPI/asyncio), simply using `socket.gethostbyname` blocks the event loop. Need to use an async DNS resolver (e.g. `asyncio.get_running_loop().getaddrinfo`) to check if the resolved IPs correspond to a private or loopback address.
**Prevention:** Always validate and resolve hostnames in `_execute_api` against a blocklist of private/loopback IPs using an async-compatible DNS resolution before making any HTTP requests.
