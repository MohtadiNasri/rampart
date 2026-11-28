---
name: secret-sweep
description: Use when asked to check a repo, folder, config file or diff for leaked secrets, API keys, tokens, passwords or private keys, or before publishing or sharing code, logs or config files.
---

# Secret Sweep

A secret that reached git is a leaked secret, even if a later commit deleted it.

## Golden rule

**Never repeat a secret in full.** Show its type, file, line and first 4 characters only.

## Procedure

1. **Scan the working tree:**
   `python3 ${CLAUDE_PLUGIN_ROOT}/skills/secret-sweep/scripts/sweep.py <path>`
   (on Windows, use `python` or `py` instead of `python3`; Python 3.8+, no dependencies)
   (add `--json` for machine output). Exit code 1 means findings.
2. **Check history** when it's a git repo:
   `git log -p --all -S '<first chars of a finding>'` to see when it was introduced and whether it was pushed.
3. **Review each hit by hand.** Drop obvious placeholders (`changeme`, `xxx`, `${VAR}`, test fixtures). Keep anything that looks real.
4. **Report and remediate,** in this order:
   1. **Rotate** the secret at its provider. This is the only real fix.
   2. Move it to a secret store or masked CI variable.
   3. Remove it from the code; purge history (`git filter-repo`) only if the repo is not public yet. Once public, assume it's compromised.
   4. Add a pre-commit guard (gitleaks or this script) so it doesn't come back.

## Output format

```
Secret sweep: <N> likely secrets in <F> files

🔴 AWS access key   config/app.yml:12   AKIA…   pushed to origin in a1b2c3d
   → Rotate in IAM, move to CI variable AWS_ACCESS_KEY_ID
```

If nothing is found, say what was scanned and that the script is pattern-based, so a clean result is not a guarantee.

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
