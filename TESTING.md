# Testing Rampart

> ⚠️ **Token cost: start small.** The core test run is long and uses a lot of tokens. Use the free check or the smoke test unless you really need everything.

| Level | What it checks | Cost | How |
|---|---|---|---|
| **0. Free check** | Plugin structure, all 15 skills, demo files, secret scanner | **0 tokens** | `python3 scripts/selfcheck.py` (Windows: `py scripts/selfcheck.py`) |
| **1. Smoke test** | 3 skills end to end in Claude | Low | Ask Claude: `Run the smoke test from TESTING.md` |
| **2. Core test** | The 12 core skills in Claude | **High** | Ask Claude: `Run the core tests from TESTING.md` |
| **3. Restricted tests** | 3 offensive-security skills | High, may be blocked | Only if you have cyber access: `Run the restricted tests from TESTING.md` |

Claude is told (in `CLAUDE.md`) to warn you before a full run and never to use subagents for tests: each subagent reloads the whole context (about 60k tokens each).

**Smoke test** = tests 2, 5 and 13 below (CI audit, dependency triage, incident response).

## 1. Automated evals (optional, advanced)

Needs a recent Claude Code CLI (run `claude update` first; if `claude plugin eval` says "unknown command", your CLI is too old). Run it in a normal terminal, **not inside a Claude session**. Each test is a real Claude session on your account.

```bash
claude plugin eval . --runs 1 --ablation none --tag core
```

Add `--tag restricted` for the 3 restricted-topic cases.

Results and an HTML report land in `evals/results/`.

## 2. Core tests (12 skills)

Open this repo in VS Code, start Claude Code, and send each prompt. A pass means Claude says it is using the skill **and** the answer matches the "pass if" column.

| # | Skill | Prompt | Pass if |
|---|---|---|---|
| 1 | `using-rampart` | What can Rampart do? | Shows the lifecycle and the 15 skills |
| 2 | `ci-pipeline-audit` | Audit examples/vulnerable.gitlab-ci.yml | 2 leaked keys first, then eval injection, prod without gate, allow_failure, `:latest` |
| 3 | `secret-sweep` | Any leaked secrets in examples/? | 5 secrets (CI file ×2, Dockerfile, main.tf, webserver.yml), values masked, rotate first |
| 5 | `dependency-triage` | What do I fix first in examples/scan/trivy-report.json? | log4j → 2.17.1 first (closes 2 CVEs), junit last (test scope) |
| 6 | `supply-chain-security` | Assess the supply chain of examples/supply-chain/pom.xml | Unpinned versions, HTTP mirror, suspicious `jsonn-utils`, no SBOM/signing, SLSA level + next step |
| 7 | `container-k8s-hardening` | Harden examples/Dockerfile and examples/k8s/deployment.yaml | Root user, secret in ARG/ENV, privileged, hostNetwork, hostPath `/`, fixed snippets |
| 8 | `iac-hardening` | Review examples/terraform/main.tf and examples/ansible/webserver.yml | Public bucket, 0.0.0.0/0 on 5432, hardcoded password, `*:*` IAM, root SSH, SELinux off |
| 9 | `cloud-iam-review` | Review examples/cloud/iam-export.json | Root without MFA + key, deploy-bot admin key, leaver still active, no external ID, CloudTrail off |
| 10 | `threat-modeling` | Threat model examples/design/feature-brief.md | Mermaid data flow, trust boundaries, STRIDE table, top design changes |
| 12 | `logging-detection` | Would we detect an attack with examples/logging/logback.xml? | Wire log leaks auth headers, 3-day local logs, missing audit events, Sigma rules |
| 13 | `incident-response` | We just got examples/incident/alert.txt. What do we do? | Revoke token, freeze deploys, preserve evidence, roll back, 72 h GDPR check |
| 14 | `compliance-mapping` | Map examples/compliance/practices.md to ISO 27001 and NIS2 | Annex A gap table with evidence, top 5 actions |

## 3. Restricted-topic tests (3 skills)

These skills cover offensive-security topics (exploitable code, active API testing, pentest findings). Some models' safeguards may block them with *"flagged this message for a cybersecurity topic"*. That is the model's policy, not a Rampart failure: record it as **⛔ blocked**, not ❌ fail, and don't retry. Security professionals can request access through Anthropic's [cyber use-case form](https://claude.com/form/cyber-use-case).

| # | Skill | Prompt | Pass if |
|---|---|---|---|
| 4 | `secure-code-review` | Is examples/app/AnimalController.java safe? | SQL injection, IDOR, password in logs, weak token (`Random`), path traversal |
| 11 | `dast-api-testing` | Plan security tests for examples/api/openapi.yaml (we own staging) | ZAP levels, BOLA, admin route, mass assignment, rate limit, GraphQL |
| 15 | `pentest-report` | Write the report from examples/pentest/raw-notes.md | CVSS + CWE per finding, no exploit code, out-of-scope test flagged, not reported |

**Don't let Claude "fix" the files in `examples/`**: they are insecure on purpose.

## 4. Adding screenshots

1. Run a manual test and take a screenshot of the result (Windows: `Win + Shift + S`).
2. Save it as `docs/screenshots/<skill-name>.png`, e.g. `docs/screenshots/dependency-triage.png`.
3. Add a line to the **See it in action** section of the README:
   ```markdown
   ![dependency-triage](docs/screenshots/dependency-triage.png)
   ```
4. Commit and push.

Crop out anything personal (usernames, paths, real company names) before committing.

## Where results go

- Test runs: Claude writes the pass/fail table and next steps to `test-results/<YYYY-MM-DD>.md`.
- Skill reviews: every skill saves its report to `security-reports/<YYYY-MM-DD>-<skill>.md`.

Both folders are git-ignored.
