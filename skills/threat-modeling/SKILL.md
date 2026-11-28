---
name: threat-modeling
description: Use when designing a new feature, service, API or architecture, when asked "what could go wrong", "is this design secure", or for a threat model, STRIDE analysis or security design review.
---

# Threat Modeling

The cheapest vulnerability to fix is the one that never gets built.

## Four questions

1. **What are we building?** Draw it.
2. **What can go wrong?** STRIDE per element.
3. **What are we doing about it?** One mitigation per threat.
4. **Did we do a good job?** Each mitigation has a test or a check.

## Procedure

1. **Sketch the data flow** in Mermaid: actors, processes, data stores, external systems, and **trust boundaries** (internet ↔ DMZ ↔ internal, user ↔ admin, tenant ↔ tenant).
2. **List assets**: what an attacker wants (personal data, credentials, money, availability, signing keys).
3. **Apply STRIDE** to every element that crosses a trust boundary:

| Threat | Question | Typical mitigation |
|---|---|---|
| **S**poofing | Can someone pretend to be another user or service? | Strong auth, mTLS, OIDC |
| **T**ampering | Can data be changed in transit or at rest? | TLS, signatures, integrity checks |
| **R**epudiation | Can someone deny an action? | Audit logs with identity and time |
| **I**nformation disclosure | Can data leak? | Encryption, least privilege, output filtering |
| **D**enial of service | Can it be overwhelmed? | Rate limits, quotas, autoscaling |
| **E**levation of privilege | Can a user gain more rights? | Authorization checks server-side, RBAC |

4. **Rank** each threat (likelihood × impact → High/Medium/Low). Keep the top 10; a 60-row list nobody reads helps no one.
5. **Turn mitigations into work**: each becomes a ticket, a test, or a design change, with an owner.

## Output format

1. Data flow diagram (Mermaid)
2. Assets and trust boundaries
3. Threat table: ID, element, STRIDE, threat, risk, mitigation, status
4. Top 3 design changes to make **before** coding starts
5. Assumptions and out-of-scope items

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
