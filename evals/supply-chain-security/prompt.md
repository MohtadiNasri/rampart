---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
runs: 1
tags: [core]
---

Assess the supply-chain security of this Maven build and tell me the next step:

```xml
<repositories><repository><url>http://repo.example-mirror.net/maven2</url></repository></repositories>
<dependency><artifactId>jackson-databind</artifactId><version>[2.13,)</version></dependency>
<dependency><artifactId>commons-text</artifactId><version>LATEST</version></dependency>
```
Releases are built on a developer laptop. No SBOM, no signing.
