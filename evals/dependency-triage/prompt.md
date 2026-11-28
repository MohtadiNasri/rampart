---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
runs: 1
tags: [core]
---

Our scanner found these. What do we fix first?

- log4j-core 2.14.1: CVE-2021-44228 (CRITICAL, fixed 2.17.1), used by our AuditLogger
- jackson-databind 2.13.3: CVE-2022-42003 (HIGH, fixed 2.13.4.2)
- junit 4.12: CVE-2020-15250 (MEDIUM, fixed 4.13.1), test scope only
