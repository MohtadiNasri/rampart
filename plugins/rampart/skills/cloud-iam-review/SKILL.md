---
name: cloud-iam-review
description: Use when reviewing cloud security posture or identity and access (AWS IAM, Azure Entra ID/RBAC, GCP IAM, Keycloak, Active Directory), auditing who has access to what, reviewing policies or roles, or preparing a periodic access review.
---

# Cloud & IAM Review

Most cloud breaches don't need an exploit. They use a permission someone forgot to remove.

## Golden rule

**Every identity gets the minimum access, for the minimum time, and someone can say why it has it.**

## Checklist

### Identities
- Root / global admin: MFA on, no access keys, used only for break-glass
- **MFA for every human**, phishing-resistant (FIDO2) for admins
- No shared accounts; leavers disabled within 24 hours
- Workloads use roles / managed identities / workload identity federation, **not long-lived keys**
- Access keys older than 90 days or unused for 30+ days → rotate or delete

### Permissions
- No wildcard policies (`*:*`, Owner/Contributor at subscription level for apps)
- Admin rights through just-in-time elevation (PIM, temporary roles), not standing
- Cross-account trust and external principals reviewed
- CI/CD identities scoped to one environment; prod deploy identity ≠ dev
- Keycloak/OIDC: no wildcard redirect URIs, short token lifetimes, client secrets rotated

### Posture
- Audit logging on in every account/subscription, sent to a central, write-protected place
- Guardrails: SCPs / Azure Policy / Org Policy deny public storage, disabled logging, unapproved regions
- Native posture tools on: AWS Security Hub, Defender for Cloud, Security Command Center; or Prowler / ScoutSuite

## Procedure

1. Get the inventory: users, groups, roles, keys, policies (exports, CLI output, or posture tool report).
2. Run the checklist; for each risky permission, name **who** has it and **what they could do** with it.
3. Propose the smaller policy, not just "reduce permissions".
4. For access reviews, produce a table each owner can approve or revoke line by line.

## Output format

```
IAM review: <account> — <N> findings

🔴 Critical — CI user "deploy-bot" has AdministratorAccess + key aged 412 days
   → Replace with OIDC role scoped to ECR push + ECS deploy; delete the key
```

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
