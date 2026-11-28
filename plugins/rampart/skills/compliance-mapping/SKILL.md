---
name: compliance-mapping
description: Use when mapping technical security controls to a framework (ISO/IEC 27001:2022 Annex A, NIS2, GDPR, SOC 2, PCI DSS, ANSSI guidance, CIS Controls), preparing audit evidence, running a gap analysis, or turning DevSecOps practices into compliance proof.
---

# Compliance Mapping

Auditors don't want promises; they want evidence. DevSecOps pipelines already produce most of it.

## Golden rule

**Every control maps to a piece of evidence that is generated automatically and kept.**

## Procedure

1. **Identify the framework(s)** and scope (which systems, which entity).
2. **Map existing practices** to controls using the table below; mark each control ✅ met, 🟡 partial, ❌ gap.
3. **Name the evidence** for each control: a file, a report, a log, a screenshot, a ticket, and where it is stored.
4. **Prioritize gaps** by audit risk and effort; propose the smallest change that produces evidence.
5. Don't claim certification-level conformity; recommend validation by the auditor or compliance officer.

## DevSecOps → framework map (starter)

| Practice | ISO 27001:2022 Annex A | NIS2 (Art. 21) | Evidence |
|---|---|---|---|
| Threat modeling | 5.8 Security in project management, 8.27 Secure architecture | Risk analysis | Threat model docs |
| Secure code review, SAST | 8.28 Secure coding, 8.29 Security testing | Secure development | MR approvals, SAST reports |
| Dependency scanning, SBOM | 8.8 Technical vulnerabilities, 5.21 ICT supply chain | Supply chain security | Scanner reports, SBOMs |
| CI/CD controls, change approval | 8.32 Change management, 8.31 Separation of environments | Secure development | Pipeline config, protected branches |
| Secrets management | 8.24 Use of cryptography, 5.17 Authentication information | Cryptography | Vault policies, rotation logs |
| Hardening, IaC scanning | 8.9 Configuration management | Basic cyber hygiene | Checkov/CIS reports |
| IAM, access reviews | 5.15 Access control, 5.18 Access rights, 8.2 Privileged access | Access control, MFA | Review records, MFA reports |
| Logging & detection | 8.15 Logging, 8.16 Monitoring activities | Incident handling | SIEM rules, retention config |
| Incident response | 5.24–5.28 Incident management | Incident handling, reporting | Runbooks, post-incident reviews |
| Backups & recovery | 8.13 Information backup, 5.30 ICT readiness | Business continuity | Restore test records |

GDPR overlay: Art. 25 (privacy by design), Art. 32 (security of processing), Art. 33 (breach notification within 72 h).

## Output format

Gap table (control, status, evidence, gap, fix, owner), then the **top 5 actions** before the next audit.

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
