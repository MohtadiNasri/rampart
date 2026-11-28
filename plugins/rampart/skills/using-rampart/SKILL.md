---
name: using-rampart
description: Use at the start of any security, DevSecOps, CI/CD, infrastructure, cloud, compliance or incident task to pick the right Rampart skill for the lifecycle phase, or when asked what Rampart can do.
---

# Using Rampart

Rampart covers the full DevSecOps loop. Find the phase, then load the skill.

```
 PLAN → CODE → BUILD → TEST → RELEASE → DEPLOY → OPERATE → MONITOR → RESPOND
   ↑                                                                    │
   └──────────────────────── GOVERN (all phases) ───────────────────────┘
```

| Phase | Situation | Skill |
|---|---|---|
| Plan | New feature, architecture or service design | `threat-modeling` |
| Code | Reviewing code or a merge request for vulnerabilities | `secure-code-review` |
| Code | Checking for leaked keys, tokens, passwords | `secret-sweep` |
| Build | Scanner output, CVEs, outdated dependencies | `dependency-triage` |
| Build | SBOM, signing, provenance, SLSA, artifact trust | `supply-chain-security` |
| Release | Reviewing a CI/CD pipeline file | `ci-pipeline-audit` |
| Test | Planning or reading DAST / API security tests | `dast-api-testing` |
| Deploy | Dockerfile, Kubernetes manifest, Helm chart | `container-k8s-hardening` |
| Deploy | Terraform, Ansible, Linux servers | `iac-hardening` |
| Operate | Cloud accounts, IAM roles, permissions, access reviews | `cloud-iam-review` |
| Monitor | Logging, alerting, detection rules, SIEM | `logging-detection` |
| Respond | Active incident, breach, compromised credential | `incident-response` |
| Govern | ISO 27001, NIS2, GDPR, SOC 2, audit evidence | `compliance-mapping` |
| Govern | Writing up security test results for a client | `pentest-report` |

## Shared rules (apply in every Rampart skill)

1. **Evidence or it didn't happen.** Every finding cites a file and line, a log line, or a command output.
2. **Every finding comes with a fix**, most effective first.
3. **Never print a secret in full.** First 4 characters only.
4. **Rank by real risk**: exploitability × exposure × impact, not raw scores.
5. **Defensive only.** Recommend fixes and detection; never produce weaponized exploits. Active testing requires written authorization for the exact scope.
6. **Say what was not checked.** A partial review that says so beats a "clean" one that hides gaps.
7. **Always deliver a report:** summary line, findings with `file:line`, "Next steps" (top 3), saved to `security-reports/<date>-<skill>.md`, with `security-reports/` added to `.gitignore` if missing.

## Standard severity scale

| Severity | Meaning | Fix within |
|---|---|---|
| 🔴 Critical | Exploitable now, severe impact | 7 days (or immediately) |
| 🟠 High | Likely exploitable or severe | 30 days |
| 🟡 Medium | Needs conditions to exploit | 90 days |
| 🔵 Low | Defense in depth | Next cycle |

When a task spans phases (e.g. "secure this repo"), run the relevant skills in lifecycle order and merge the findings into one ranked list.
