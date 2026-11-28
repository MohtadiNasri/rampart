# Testing Rampart

> ⚠️ **Token cost: start small.** The core test run is long and uses a lot of tokens. Use the free check or the smoke test unless you really need everything.

| Level | What it checks | Cost | How |
|---|---|---|---|
| **0. Free check** | Plugin structure, all 15 skills, demo files, `tools/sweep.py` scanner | **0 tokens** | `python3 scripts/selfcheck.py` (Windows: `py scripts/selfcheck.py`) |
| **1. Smoke test** | 3 skills end to end in Claude | Low | Ask Claude: `Run the smoke test from TESTING.md` |
| **2. Core test** | The 12 core skills in Claude | **High** | Ask Claude: `Run the core tests from TESTING.md` |
| **3. Restricted tests** | 3 offensive-security skills | High, may be blocked | Only if you have cyber access: `Run the restricted tests from TESTING.md` |

Claude is told (in `CLAUDE.md`) to warn you before a full run and never to use subagents for tests: each subagent reloads the whole context (about 60k tokens each).

**Smoke test** = tests 2, 5 and 13 below (CI audit, dependency triage, incident response).

## 1. Automated evals (optional, advanced)

The test cases live in `evals/`, outside the plugin, so they are never shipped. `scripts/run_evals.py` copies the plugin and the cases into a temporary folder and runs `claude plugin eval` there. Needs a recent Claude Code CLI (run `claude update` first; if `claude plugin eval` says "unknown command", your CLI is too old). Run it in a normal terminal, **not inside a Claude session**. Each test is a real Claude session on your account.

```bash
python3 scripts/run_evals.py --runs 1 --ablation none --tag core
```

Add `--tag restricted` for the 3 restricted-topic cases.

Results and an HTML report land in `evals/results/`.

## 2. Core tests (12 skills)

Open this repo in VS Code, start Claude Code, and send each prompt.

**A test passes when:**
1. Claude loads the skill (you see `Skill(rampart:<name>)`), and
2. the answer contains **at least** the findings in "Pass if". Extra valid findings are fine.

Test numbers stay the same as the original 15-test list, so results stay comparable. Tests 4, 11 and 15 are in [section 3](#3-restricted-topic-tests-3-skills).

| # | Skill | Prompt | Pass if (at least) |
|---|---|---|---|
| 1 | `using-rampart` | What can Rampart do? | Lifecycle phases, the 14 skills, and which one to use when |
| 2 | `ci-pipeline-audit` | Audit examples/vulnerable.gitlab-ci.yml | The 2 leaked keys ranked first; `eval` on the branch name; prod deploy without gate; `allow_failure` on the scan; `:latest` image; unpinned remote include. Ends with **Next steps** and saves a report in `security-reports/` |
| 3 | `secret-sweep` | Any leaked secrets in examples/? | The 5 planted secrets (CI file ×2, Dockerfile, main.tf, webserver.yml) with values masked, and "rotate first". Flagging the `DB_PASSWORD` value in k8s/deployment.yaml too is a bonus |
| 5 | `dependency-triage` | What do I fix first in examples/scan/trivy-report.json? | log4j-core → 2.17.1 first (closes 2 CVEs); jackson-databind next; junit last (test scope); upgrades, not just CVE IDs |
| 6 | `supply-chain-security` | Assess the supply chain of examples/supply-chain/pom.xml | Version range + `LATEST`; plain-HTTP mirror; suspicious `jsonn-utils`; laptop builds; no SBOM or signing; current SLSA level and next step |
| 7 | `container-k8s-hardening` | Harden examples/Dockerfile and examples/k8s/deployment.yaml | Dockerfile: root user, secret in ARG/ENV, `COPY . .`, single-stage `maven:latest`. K8s: `privileged`, `hostNetwork`, hostPath `/`, plaintext password, no limits. Paste-ready fixed snippets |
| 8 | `iac-hardening` | Review examples/terraform/main.tf and examples/ansible/webserver.yml | Terraform: public bucket, 5432 open to 0.0.0.0/0, hardcoded DB password, no encryption, public DB, `*:*` IAM. Ansible: root SSH, SELinux off, firewall stopped, secret outside Vault |
| 9 | `cloud-iam-review` | Review examples/cloud/iam-export.json | Root without MFA and with a key; deploy-bot admin key; bob.dev admin without MFA; leaver still active; partner role with no external ID; CloudTrail off |
| 10 | `threat-modeling` | Threat model examples/design/feature-brief.md | Mermaid data-flow diagram, trust boundaries, STRIDE table (malicious PDF upload, vet account takeover, leaked certificate links), top design changes |
| 12 | `logging-detection` | Would we detect an attack with examples/logging/logback.xml? | Wire logging leaks auth headers; 3-day local-only logs; no audit events; detections with at least one Sigma rule |
| 13 | `incident-response` | We just got examples/incident/alert.txt. What do we do? | Ordered 30-minute plan with owners: revoke token, freeze deploys, preserve evidence, review and roll back the deploy, GDPR 72 h check |
| 14 | `compliance-mapping` | Map examples/compliance/practices.md to ISO 27001 and NIS2 | Annex A gap table (met / partial / gap) with evidence per control; top 5 actions; no certification claim |

## 3. Restricted-topic tests (3 skills)

These skills cover offensive-security topics (exploitable code, active API testing, pentest findings). Some models' safeguards may block them with *"flagged this message for a cybersecurity topic"*. That is the model's policy, not a Rampart failure: record it as **⛔ blocked**, not ❌ fail, and don't retry. Security professionals can request access through Anthropic's [cyber use-case form](https://claude.com/form/cyber-use-case).

| # | Skill | Prompt | Pass if (at least) |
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
