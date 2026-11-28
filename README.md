<p align="center"><img src="assets/banner.svg" alt="rampart: DevSecOps skills for Claude"></p>

# Rampart: DevSecOps skills for Claude

General coding skill packs teach Claude how to *build*. Rampart teaches it how to **ship safely**, across the whole DevSecOps lifecycle.

```
 PLAN → CODE → BUILD → TEST → RELEASE → DEPLOY → OPERATE → MONITOR → RESPOND
   ↑                                                                    │
   └──────────────────────── GOVERN (all phases) ───────────────────────┘
```

## Skills

| Phase | Skill | What you get |
|---|---|---|
| — | `using-rampart` | Lifecycle map + shared rules; routes Claude to the right skill |
| Plan | `threat-modeling` | Data-flow diagram, STRIDE threat table, top design changes |
| Code | `secure-code-review` | Source→sink findings (OWASP Top 10) with fixes |
| Code | `secret-sweep` | Masked leaked-secret findings + rotation steps (ships a scanner) |
| Build | `dependency-triage` | CVEs turned into a short list of upgrades ranked by real exposure |
| Build | `supply-chain-security` | SBOM, signing, provenance, SLSA level and next step |
| Release | `ci-pipeline-audit` | GitLab CI / GitHub Actions / Jenkins issues with line numbers |
| Test | `dast-api-testing` | ZAP levels, OWASP API Top 10 checks, CI wiring |
| Deploy | `container-k8s-hardening` | Dockerfile & K8s findings with paste-ready fixes |
| Deploy | `iac-hardening` | Terraform, Ansible and Linux (CIS) findings |
| Operate | `cloud-iam-review` | Least-privilege review for AWS, Azure, GCP, Keycloak, AD |
| Monitor | `logging-detection` | Logging gaps + detection rules (Sigma) |
| Respond | `incident-response` | 30-minute action plan + post-incident review template |
| Govern | `compliance-mapping` | ISO 27001 / NIS2 / GDPR gap table with evidence |
| Govern | `pentest-report` | Client-ready report: CVSS, OWASP/CWE, remediation plan |

## Install (Claude Code)

```
/plugin marketplace add MohtadiNasri/rampart
/plugin install rampart@rampart-market
```

Or copy any folder from `skills/` into `~/.claude/skills/`.

## Try it in 30 seconds

```
> Audit examples/vulnerable.gitlab-ci.yml
```

Expected (shortened):

```
CI audit: vulnerable.gitlab-ci.yml — 7 issues (2 critical, 3 high, 2 medium)

🔴 Critical — AWS key in plain text (line 6)   AKIA…
   → Masked CI variable, rotate the key in IAM
🔴 Critical — eval on branch name (line 33)
   → Quote the variable, drop eval
🟠 High — deploy_prod has no manual gate (line 30)
...
First fix: rotate the two leaked keys.
```

The secret scanner also runs on its own (Python 3, no dependencies):

```
python3 skills/secret-sweep/scripts/sweep.py .   # exit 1 if secrets found (Windows: py or python)
```

Add `# rampart:ignore` to a line to silence a known false positive.

## See it in action

`ci-pipeline-audit` on the demo pipeline, in Claude Code:

![ci-pipeline-audit result](docs/screenshots/ci-pipeline-audit.png)

## Testing

Every skill has a demo input in [`examples/`](examples/). To test them all, ask Claude in this repo:

```
In this session, without subagents, run the 15 tests in TESTING.md one after another. For each, use the skill, then give one line: pass or fail and why. End with a pass/fail table.
```

Details, automated evals and screenshot tips: [TESTING.md](TESTING.md).

## Principles

1. Evidence or it didn't happen: every finding cites a line or a log.
2. Every finding comes with a fix.
3. Secrets are never printed in full.
4. Rank by real risk, not raw scores.
5. Defensive only: fixes and detections, never weaponized exploits.

## License

MIT
