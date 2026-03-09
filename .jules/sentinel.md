## 2026-02-03 - [Permissive CORS Configuration]
**Vulnerability:** The backend was configured with `allow_origins=["*"]` and `allow_credentials=True`, which is a security risk allowing potential Cross-Site Request Forgery (CSRF) or unauthorized cross-origin access.
**Learning:** Developers often default to `*` for convenience during development, but this must be strictly restricted in production. Hardcoding `*` overrides environment variables designed to control this.
**Prevention:** Use `os.getenv("ALLOWED_ORIGINS")` to dynamically configure CORS policies and validate that it defaults to safe values (e.g., localhost) rather than `*`.
## 2025-03-08 - [Server-Side Request Forgery in API Tool Execution]
**Vulnerability:** The `_execute_api` method in `backend/app/tools_registry.py` accepted any user-defined URL via the tool configuration without validating if the hostname resolved to internal infrastructure (SSRF).
**Learning:** This could be leveraged by a malicious user to access local or private internal services (e.g. AWS Metadata, internal databases running on loopback, or LAN endpoints) behind the API firewall, allowing possible data exfiltration or unauthenticated configuration commands. Doing DNS resolution must not block the event loop in `asyncio`.
**Prevention:** Used `urlparse` combined with the async resolver `asyncio.get_running_loop().getaddrinfo()` to validate the extracted hostname against standard disallowed internal IP ranges via the python `ipaddress` library before issuing any `httpx` HTTP requests.
