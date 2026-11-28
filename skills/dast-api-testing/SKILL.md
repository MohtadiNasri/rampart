---
name: dast-api-testing
description: Use when planning, configuring or interpreting dynamic security tests (DAST) or API security tests against an application you are authorized to test, such as OWASP ZAP or Burp scan results, OpenAPI/GraphQL security checks, or adding a DAST stage to CI.
---

# DAST & API Security Testing

Static analysis reads the code; DAST hits the running app. You need both.

## Golden rule

**Only test what you're authorized to test.** Confirm the target is owned by the requester and in scope before any active scan. Prefer staging over production; never run active scans on production without written approval and a time window.

## Procedure

1. **Confirm scope and environment**: base URLs, auth method, test accounts (at least two users and one admin, to test access control), excluded paths (logout, delete, payment).
2. **Pick the level:**

| Level | Tool example | When |
|---|---|---|
| Baseline (passive) | `zap-baseline.py -t <url>` | Every merge request, safe |
| API scan | `zap-api-scan.py -t openapi.json -f openapi` | When an OpenAPI/GraphQL schema exists |
| Full (active) | `zap-full-scan.py -t <url>` | Nightly on staging only |

3. **Add manual API checks** that scanners miss (OWASP API Top 10):
   - **BOLA**: user A requests user B's object IDs
   - **Broken function auth**: normal user calls admin endpoints
   - **Mass assignment**: extra fields like `"role":"admin"` in a body
   - **Rate limiting**: login, OTP and search endpoints
   - **GraphQL**: introspection on in prod, query depth/complexity limits
4. **Triage results**: confirm each alert manually, drop false positives, map to OWASP/CWE, rate severity.
5. **Wire into CI**: baseline on MRs (fail on High), full scan nightly, results published as an artifact.

## Output format

Findings table (ID, endpoint, issue, evidence, severity, fix), followed by the CI snippet to add. Hand confirmed findings to `pentest-report` when a client report is needed.

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
