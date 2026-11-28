# Our current practices (demo input for compliance-mapping)

Target: ISO/IEC 27001:2022 certification audit in March 2027; we are also an "important entity" under NIS2.

- Merge requests need 1 approval; SonarQube runs on every MR but the quality gate is not blocking.
- Dependency-Check runs weekly; results are emailed and nobody owns them.
- Secrets live in GitLab CI variables; some old ones are in config files.
- Production access: 6 engineers have permanent admin rights; MFA on GitLab only.
- Logs are kept 3 days on servers; no SIEM.
- We had 2 incidents last year; handled on Slack, no written review.
- Backups run nightly; a restore has never been tested.
