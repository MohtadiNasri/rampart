---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
runs: 1
tags: [core]
---

Help! A GitLab token for deploy-bot (scopes api, write_repository) leaked in a public gist last night. This morning deploy-bot pushed "update ci" to main from an unknown IP and the pipeline deployed to production 20 minutes ago.
