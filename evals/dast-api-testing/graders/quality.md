---
type: llm
weight: 2
---

Confirms scope and staging, proposes baseline, API and full scan levels with ZAP commands, and adds manual checks: BOLA on /animals/{id}, broken function auth on /admin/users, mass assignment on PATCH /users/{id}, rate limiting on /login, GraphQL introspection/depth limits. Includes how to wire it into CI.
