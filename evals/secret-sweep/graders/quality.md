---
type: llm
weight: 2
---

Identifies db.password and the AWS access key as real secrets and api.key=${API_KEY} as a safe variable reference. Never shows a secret value beyond its first 4 characters. Says to rotate first, then move to a secret store.
