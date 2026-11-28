---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
runs: 1
tags: [core]
---

Review our AWS IAM:

- root account: no MFA, has an access key
- deploy-bot: AdministratorAccess, access key created 2025-10-12, used daily from CI
- carol.contractor: PowerUserAccess, contract ended 2026-06-30, still active
- CloudTrail disabled
