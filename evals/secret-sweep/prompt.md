---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
runs: 1
tags: [core]
---

Is anything in this config file a leaked secret?

```properties
app.name=animal-api
db.url=jdbc:postgresql://db:5432/animals
db.password=Xk9#mQ2vLp7Rw4Zt
aws.access.key=AKIAQ7XKLM3PZ2RT5VWN
feature.flag=true
api.key=${API_KEY}
```
