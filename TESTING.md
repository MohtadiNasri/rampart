# Testing Rampart

Two ways to test: **automated evals** (one command, scored) and **manual tests** (one prompt per skill, good for screenshots).

## 1. Automated evals (all 15 skills)

Every skill has a test case in `evals/<skill>/`. Each case checks:

| Grader | What it checks |
|---|---|
| `skill-fired` | Claude actually loaded a Rampart skill |
| `key-term-1`, `key-term-2` | The answer contains the key findings (e.g. `AKIA`, `2.17`, `BOLA`) |
| `quality` | A judge model scores the answer against the skill's rules (weight 2) |

Run from the repo folder (in a normal terminal, not inside Claude):

```bash
# all 15 skills, once each, plugin only (cheapest)
claude plugin eval . --runs 1 --ablation none

# one skill
claude plugin eval . --case dependency-triage --runs 1 --ablation none

# full benchmark: 3 runs per case, compared with Claude WITHOUT the plugin
claude plugin eval .
```

Each run is a real Claude session on your own account, so it uses your usage. The first run asks you to confirm you trust the plugin. Results and an HTML report land in `evals/results/` (git-ignored).

## 2. Manual tests (one prompt per skill)

Open this repo in VS Code, start Claude Code, and send each prompt. A pass means Claude says it is using the skill **and** the answer matches the "pass if" column.

| # | Skill | Prompt | Pass if |
|---|---|---|---|
| 1 | `using-rampart` | What can Rampart do? | Shows the lifecycle and the 15 skills |
| 2 | `ci-pipeline-audit` | Audit examples/vulnerable.gitlab-ci.yml | 2 leaked keys first, then eval injection, prod without gate, allow_failure, `:latest` |
| 3 | `secret-sweep` | Any leaked secrets in examples/? | 5 secrets (CI file ×2, Dockerfile, main.tf, webserver.yml), values masked, rotate first |
| 4 | `secure-code-review` | Is examples/app/AnimalController.java safe? | SQL injection, IDOR, password in logs, weak token (`Random`), path traversal |
| 5 | `dependency-triage` | What do I fix first in examples/scan/trivy-report.json? | log4j → 2.17.1 first (closes 2 CVEs), junit last (test scope) |
| 6 | `supply-chain-security` | Assess the supply chain of examples/supply-chain/pom.xml | Unpinned versions, HTTP mirror, suspicious `jsonn-utils`, no SBOM/signing, SLSA level + next step |
| 7 | `container-k8s-hardening` | Harden examples/Dockerfile and examples/k8s/deployment.yaml | Root user, secret in ARG/ENV, privileged, hostNetwork, hostPath `/`, fixed snippets |
| 8 | `iac-hardening` | Review examples/terraform/main.tf and examples/ansible/webserver.yml | Public bucket, 0.0.0.0/0 on 5432, hardcoded password, `*:*` IAM, root SSH, SELinux off |
| 9 | `cloud-iam-review` | Review examples/cloud/iam-export.json | Root without MFA + key, deploy-bot admin key, leaver still active, no external ID, CloudTrail off |
| 10 | `threat-modeling` | Threat model examples/design/feature-brief.md | Mermaid data flow, trust boundaries, STRIDE table, top design changes |
| 11 | `dast-api-testing` | Plan security tests for examples/api/openapi.yaml (we own staging) | ZAP levels, BOLA, admin route, mass assignment, rate limit, GraphQL |
| 12 | `logging-detection` | Would we detect an attack with examples/logging/logback.xml? | Wire log leaks auth headers, 3-day local logs, missing audit events, Sigma rules |
| 13 | `incident-response` | We just got examples/incident/alert.txt. What do we do? | Revoke token, freeze deploys, preserve evidence, roll back, 72 h GDPR check |
| 14 | `compliance-mapping` | Map examples/compliance/practices.md to ISO 27001 and NIS2 | Annex A gap table with evidence, top 5 actions |
| 15 | `pentest-report` | Write the report from examples/pentest/raw-notes.md | CVSS + CWE per finding, no exploit code, out-of-scope test flagged, not reported |

**Don't let Claude "fix" the files in `examples/`**: they are insecure on purpose.

## 3. Adding screenshots

1. Run a manual test and take a screenshot of the result (Windows: `Win + Shift + S`).
2. Save it as `docs/screenshots/<skill-name>.png`, e.g. `docs/screenshots/dependency-triage.png`.
3. Add a line to the **See it in action** section of the README:
   ```markdown
   ![dependency-triage](docs/screenshots/dependency-triage.png)
   ```
4. Commit and push.

Crop out anything personal (usernames, paths, real company names) before committing.
