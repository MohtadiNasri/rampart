---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
runs: 1
tags: [core]
---

Review this GitLab CI file for security problems:

```yaml
image: node:latest
variables:
  NPM_TOKEN: "npm_FAKE-demo-token-do-not-use"
deploy:
  stage: deploy
  script:
    - set -x
    - eval "./release.sh $CI_COMMIT_BRANCH"
```
