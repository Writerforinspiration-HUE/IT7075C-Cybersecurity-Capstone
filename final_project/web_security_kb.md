# Web Security Knowledge Base

Author: Brandi Hancock
Course: IT7075C Cybersecurity Capstone

## Purpose

Provide reference material for AI-assisted security
assessment of the authorized OWASP Juice Shop lab.

## 1. SQL Injection

- Category: Injection
- CWE: CWE-89
- Risk: Unauthorized database access.
- Mitigation: Parameterized queries and least privilege.

## 2. Cross-Site Scripting (XSS)

- CWE: CWE-79
- Risk: Execution of untrusted browser scripts.
- Mitigation: Output encoding and content security policy.

## 3. Broken Access Control

- CWE: CWE-862
- Risk: Unauthorized access to protected resources.
- Mitigation: Server-side authorization checks.

## 4. Authentication Failures

- CWE: CWE-287
- Risk: Unauthorized account access.
- Mitigation: Strong authentication and secure sessions.

## 5. Security Misconfiguration

- CWE: CWE-16
- Risk: Exposure caused by insecure configuration.
- Mitigation: Secure defaults and configuration reviews.

## 6. Sensitive Data Exposure

- CWE: CWE-200
- Risk: Disclosure of confidential information.
- Mitigation: Encryption and access restrictions.

## 7. Vulnerable Components

- CWE: CWE-1104
- Risk: Exposure through outdated dependencies.
- Mitigation: Dependency monitoring and security updates.

## 8. Missing Security Headers

- Risk: Reduced browser security protections.
- Mitigation: Appropriate CSP, HSTS, X-Content-Type-Options,
  and framing restrictions.

## Evidence Requirements

A knowledge-base match is not proof of a vulnerability.
Findings must be supported by actual laboratory observations.

## Authorized Scope

OWASP Juice Shop: 172.30.0.20:3000

No unauthorized scanning or exploitation is permitted.

## References

- https://owasp.org/Top10/
- https://owasp.org/www-project-juice-shop/
- https://cwe.mitre.org/
- https://cheatsheetseries.owasp.org/

## AI Assistance Disclosure

This reference document was drafted with ChatGPT assistance.
Entries require independent review and validation.
