## 2025-03-04 - Exponentiation DoS Vulnerability in `eval()`
**Vulnerability:** The `calculator` tool used `eval()` which inherently poses severe security risks. While it filtered character sets limiting it to `0123456789+-*/(). `, it didn't prevent exponentiation using `**`.
**Learning:** `eval()` allows for arbitrarily large calculations that can consume significant CPU time and memory, resulting in a Denial of Service (DoS) attack when given exponentiation or extremely long expressions.
**Prevention:** Block specific operators like `**` that can cause computational complexity issues, and enforce strict length limits (e.g., 300 characters) on inputs passed to `eval()` or similar evaluation engines to bound resource consumption.
