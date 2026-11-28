---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
runs: 1
tags: [core]
---

Threat model this feature before we build it: external veterinarians log in with email and password to a new public web app, upload PDF certificates to S3, a worker runs OCR and writes to PostgreSQL, and farm owners get an email link to the certificate.
