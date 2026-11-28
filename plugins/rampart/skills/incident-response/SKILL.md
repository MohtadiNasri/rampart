---
name: incident-response
description: Use when there is a suspected or active security incident (leaked credential, compromised account or server, malware, data breach, suspicious activity, ransomware), when writing an incident runbook, or when writing a post-incident review.
---

# Security Incident Response

In an incident, speed matters, but order matters more. Contain first, investigate second, clean third.

## Golden rules

- **Preserve evidence before you destroy it.** Snapshot, export logs, then rebuild.
- **Assume the attacker can read your normal channels.** Coordinate out of band if accounts may be compromised.
- **Write everything down with timestamps (UTC)** from minute one.

## Phases (NIST SP 800-61 style)

1. **Triage (first 15 min)**
   - What was observed, by whom, when? What systems and data are involved?
   - Severity: SEV1 (active breach / prod data), SEV2 (contained compromise), SEV3 (suspicious, unconfirmed)
   - Name an **incident lead** and a **scribe**.
2. **Contain**
   - Leaked secret → **rotate/revoke now**, then look for use in logs
   - Compromised account → disable, revoke sessions and tokens, reset MFA
   - Compromised host/pod → isolate from network (don't power off: memory is evidence), snapshot disk
   - Compromised pipeline → freeze deploys, rotate all CI variables, audit recent releases
3. **Investigate**: build a timeline from logs: initial access → actions → data touched. Find the root cause, not just the symptom.
4. **Eradicate & recover**: rebuild from known-good images, patch the root cause, restore from clean backups, monitor closely for recurrence.
5. **Notify**: legal and data-protection officer early. **GDPR: personal data breaches must be reported to the authority (CNIL in France) within 72 hours** of becoming aware, unless unlikely to be a risk. NIS2 entities have an early warning within 24 hours. Confirm obligations with your DPO/legal.
6. **Learn**: blameless post-incident review within 5 working days, using `templates/post-incident-review.md`.

## Output

During an incident: a short, ordered action list for the next 30 minutes, with owner per action. After: the completed post-incident review.

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
