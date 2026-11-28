---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
runs: 1
tags: [core]
---

Would we notice an attack? Our app logs to /var/log/app.log on the pod, kept 3 days, with org.apache.http.wire at DEBUG. No SIEM, no audit events for logins, role changes or exports.
