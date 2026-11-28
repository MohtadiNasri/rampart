---
name: logging-detection
description: Use when designing security logging, reviewing what an application or platform logs, writing or tuning detection rules and alerts (Sigma, SIEM queries, Wazuh, Elastic, Splunk, Microsoft Sentinel, Falco), or asking "would we notice if we were attacked?".
---

# Logging & Detection

If it isn't logged, it didn't happen. If nobody is alerted, it doesn't matter that it was logged.

## Golden rule

**Log security events with who, what, when, where and result, ship them off the host, and alert on the few that matter.**

## What to log (minimum)

| Source | Events |
|---|---|
| Application | Logins (success/failure), MFA events, password resets, permission denied, admin actions, data exports, input validation failures |
| Identity provider | Sign-ins, risky sign-ins, role changes, new app consents, token issuance anomalies |
| Cloud | Audit trail (API calls), IAM changes, logging disabled, public exposure changes |
| CI/CD | Pipeline definition changes, protected variable changes, manual deploys, runner registration |
| Kubernetes | API audit log, exec into pods, new privileged pods, RBAC changes (runtime: Falco) |
| Servers | auditd, sudo use, SSH logins, new users, service changes |

**Never log** passwords, tokens, full card numbers or unnecessary personal data. Use structured JSON with a correlation ID.

## Detection starter pack

| Detection | Signal |
|---|---|
| Brute force / spraying | Many failures across many accounts from one source, or one account from many |
| Impossible travel | Same user, distant locations, short interval |
| Privilege escalation | User added to admin group / role outside a change window |
| Defense evasion | Audit logging disabled, log retention reduced, security agent stopped |
| Secret abuse | Access key used from a new country or ASN |
| Pipeline tampering | `.gitlab-ci.yml` or workflow changed on a protected branch without review |
| Container breakout attempt | Shell spawned in a production container, write to `/etc` |

## Procedure

1. Map current log sources against the table; list gaps by risk.
2. Write rules in **Sigma** (portable) plus the target SIEM syntax when known.
3. For each rule give: what it detects, false-positive sources, severity, and the **first response step** (link to `incident-response`).
4. Check retention (≥ 1 year searchable for security logs is common; follow local law, e.g. NIS2/sector rules) and that logs are tamper-protected.

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
