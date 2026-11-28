---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
runs: 1
tags: [core]
---

Harden this Kubernetes deployment:

```yaml
spec:
  hostNetwork: true
  containers:
    - name: api
      image: registry.example.com/api:latest
      securityContext:
        privileged: true
```
