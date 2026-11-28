<p align="center"><img src="assets/banner.svg" alt="rampart: DevSecOps skills for Claude"></p>

<p align="center">
  <b>14 DevSecOps skills + 1 guide for Claude Code</b>, from threat modeling to incident response.<br>
  Every finding comes with a line number, a severity and a fix.
</p>

---

## Quick start

**1. Install** (in Claude Code, terminal mode):

```
/plugin marketplace add MohtadiNasri/rampart
/plugin install rampart@rampart-market
```

**2. Use it.** Ask normally, and Claude picks the right skill:

```
Audit .gitlab-ci.yml
What do I fix first in this Trivy report?
Threat model this feature before we build it
```

Or call one directly: type `/rampart` and choose from the list.

**3. Try the demo** (from a clone of this repo): `Audit examples/vulnerable.gitlab-ci.yml`

> **VS Code:** skills work in both the Claude panel and the terminal. Only the `/plugin` install commands need the terminal (setting **Claude Code: Use Terminal**).

## Update

In Claude Code (terminal mode), type `/plugin` → **Marketplaces** → `rampart-market`, then:

- **Update marketplace** to get the latest version now, or
- **Enable auto-update** to get new versions automatically.

Restart Claude afterwards so it loads the new skills. From a normal terminal, the same thing is:

```
claude plugin marketplace update rampart-market
claude plugin update rampart@rampart-market
```

## Install just one skill

Need only one? Copy its folder into your personal skills; no plugin needed.

```bash
git clone --depth 1 https://github.com/MohtadiNasri/rampart
cp -r rampart/plugins/rampart/skills/dependency-triage ~/.claude/skills/
```

```powershell
# Windows (PowerShell)
git clone --depth 1 https://github.com/MohtadiNasri/rampart
Copy-Item -Recurse rampart\plugins\rampart\skills\dependency-triage "$env:USERPROFILE\.claude\skills\"
```

Start a new Claude session to load it. `ci-pipeline-audit` uses the scanner from `secret-sweep`, so copy both.

## Skills

| Phase | Skill | You get |
|---|---|---|
| Plan | `threat-modeling` | Data-flow diagram, STRIDE table, design changes |
| Code | `secure-code-review` ⚠️ | Source → sink findings (OWASP Top 10) with fixes |
| Code | `secret-sweep` | Masked leaked secrets + rotation steps |
| Build | `dependency-triage` | CVEs → a short list of upgrades, ranked by real exposure |
| Build | `supply-chain-security` | SBOM, signing, provenance, SLSA next step |
| Release | `ci-pipeline-audit` | GitLab CI / GitHub Actions / Jenkins issues by line |
| Test | `dast-api-testing` ⚠️ | ZAP plan, OWASP API Top 10 checks, CI wiring |
| Deploy | `container-k8s-hardening` | Dockerfile & Kubernetes fixes, paste-ready |
| Deploy | `iac-hardening` | Terraform, Ansible, Linux (CIS) findings |
| Operate | `cloud-iam-review` | Least privilege for AWS, Azure, GCP, Keycloak, AD |
| Monitor | `logging-detection` | Logging gaps + Sigma detection rules |
| Respond | `incident-response` | 30-minute action plan + post-incident review |
| Govern | `compliance-mapping` | ISO 27001 / NIS2 / GDPR gaps with evidence |
| Govern | `pentest-report` ⚠️ | Client-ready report: CVSS, CWE, remediation plan |
| — | `using-rampart` | Lifecycle map; routes Claude to the right skill |

⚠️ Offensive-security topics: some models' safeguards may block these. See [Troubleshooting](#troubleshooting).

Every skill ends with **Next steps** and saves its report to `security-reports/<date>-<skill>.md`, adding that folder to `.gitignore` so reports are never committed.

## See it in action

**Audit with ranked findings**, each with a line number and a fix:

![ci-pipeline-audit result](docs/screenshots/ci-pipeline-audit.png)

**Every review ends with Next steps** and saves a full report ([read a sample report](docs/sample-report.md)):

![Next steps and saved report](docs/screenshots/next-steps.png)

**Tested:** free self-check plus a 3-skill smoke test, with results written to `test-results/`:

![Smoke test 3/3 passed](docs/screenshots/smoke-test.png)

## Light on tokens

About **900–1,400 tokens** per session for the skill descriptions, plus **550–1,200** when a skill runs. The exact figure depends on the model; check yours with `claude plugin details rampart`. That's a small part of a typical session, most of which is Claude Code itself and the files it reads.

## Testing

```bash
python3 scripts/selfcheck.py     # free: structure, 15 skills, demo files, scanner (Windows: py)
```

Then, in Claude: `Run the smoke test from TESTING.md` (3 skills, low cost). Results are saved to `test-results/`. The bigger runs are expensive; read [TESTING.md](TESTING.md) first.

## Troubleshooting

- **`python3` not found (Windows):** use `py` or `python`.
- **`/plugin` isn't available:** you're in the VS Code panel; switch to terminal mode for install commands.
- **"Safeguards flagged this message for a cybersecurity topic":** some models restrict certain security requests. Security professionals can request access through Anthropic's [cyber use-case form](https://claude.com/form/cyber-use-case).
- **Standalone secret scanner:** clone the repo and run `python3 tools/sweep.py <path>` (no dependencies). Add `# rampart:ignore` to a line to silence a false positive.

## Principles

Evidence for every finding · a fix for every finding · secrets never printed in full · rank by real risk · defensive only, no weaponized exploits.

## Privacy

Rampart sends nothing anywhere; reports stay on your machine. See [PRIVACY.md](PRIVACY.md).

## License

[MIT](LICENSE)
