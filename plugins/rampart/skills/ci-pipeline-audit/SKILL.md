---
name: ci-pipeline-audit
description: Use when asked to review, audit or harden a CI/CD pipeline file (.gitlab-ci.yml, GitHub Actions workflows, Jenkinsfile, CI templates), or before merging changes to one.
---

# CI Pipeline Audit

A pipeline holds the keys to production. Treat it as the most privileged code in the repo.

## Golden rule

**Every finding cites a line and comes with a concrete fix.** No line, no finding.

## Procedure

1. **Map the pipeline.** List stages, jobs, included templates, runners/tags, and which jobs can reach production or a registry.
2. **Run the checklist below** job by job. Follow `include:` / `uses:` references when they are in the repo; when they are remote, say they were not inspected.
3. **Run the secret scanner** on the pipeline and the build files it uses:
   `python3 ${CLAUDE_PLUGIN_ROOT}/skills/secret-sweep/scripts/sweep.py <path>`
   (on Windows, use `python` or `py` instead of `python3`; Python 3.8+, no dependencies)
4. **Rank and report** using the output format.

## Checklist

| Area | Red flag | Fix |
|---|---|---|
| Secrets | Tokens, keys or passwords written in YAML, `pom.xml`, `settings.xml`, `.npmrc` | Masked + protected CI variable, rotate the leaked value |
| Images | `:latest` or untagged images | Pin a version, ideally a digest |
| Third-party code | Remote includes / actions on a branch (`@main`) | Pin to a tag or commit SHA |
| Privilege | `privileged: true`, Docker-in-Docker without need, shared runners on prod jobs | Dedicated tagged runners, rootless builds (Kaniko, Buildah) |
| Production gates | Deploy jobs without `when: manual`, protected branches or environments | Protected environment + manual approval |
| Supply chain | No SAST, dependency scan, container scan or SBOM | Add scanning stages that fail on Critical |
| Scan honesty | `allow_failure: true` on security jobs | Fail the pipeline, or document an accepted-risk exception |
| Injection | Untrusted input (branch names, MR titles) pasted into shell | Quote variables, never `eval` them |
| Artifacts | Long `expire_in`, artifacts containing `.env` or credentials | Short expiry, exclude secret files |
| Logs | `set -x`, printing secret variables, verbose HTTP logging with auth headers | Remove, rely on masking |

## Output format

```
CI audit: <file> — <N> issues (<C> critical, <H> high, <M> medium)

🔴 Critical — <title> (line X)
   <one-line evidence>
   → <fix>
```

End with the **one change to make first**. Never print a secret value in full: show only its first 4 characters.

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
