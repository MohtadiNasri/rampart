---
name: secure-code-review
description: Use when reviewing source code, a diff, a merge request or a pull request for security vulnerabilities, when triaging SAST results (SonarQube, Semgrep, CodeQL, SpotBugs), or when asked "is this code safe?".
---

# Secure Code Review

Read code the way an attacker would: start from the inputs and follow them.

## Procedure

1. **Find the entry points**: HTTP endpoints, GraphQL resolvers, message consumers, CLI args, file uploads, scheduled jobs reading external data.
2. **Trace each input to a sink** (source → sink). Flag any path with no validation or encoding between them.
3. **Check authorization at every entry point**, not just authentication. Can user A reach user B's object by changing an ID?
4. **Run the checklist**, then any SAST tool available, and merge results. A SAST hit without a reachable source is a false positive: say so.

## Checklist (OWASP Top 10 oriented)

| Area | Look for | Fix |
|---|---|---|
| Broken access control | Missing role/ownership check, IDOR, admin routes without guard | Server-side check per object (`@PreAuthorize`, policy layer) |
| Injection | String-built SQL/JPQL/HQL, shell, LDAP, template | Parameterized queries, safe APIs, allowlists |
| XSS | Unescaped output, `innerHTML`, `dangerouslySetInnerHTML` | Context-aware encoding, CSP |
| SSRF | Server fetching user-supplied URLs | Allowlist hosts, block internal ranges and metadata IPs |
| Deserialization | Java native, `pickle`, YAML `load`, polymorphic Jackson | Safe formats, type allowlists |
| Crypto | MD5/SHA-1 for passwords, ECB, hardcoded keys, `Random` for tokens | Argon2/bcrypt, AES-GCM, `SecureRandom`, key vault |
| Auth & sessions | JWT `alg: none` accepted, no expiry, tokens in URLs | Validate signature, issuer, audience, expiry |
| Error handling | Stack traces or SQL errors returned to users | Generic message to client, details to logs |
| Logging | Passwords, tokens, personal data in logs | Mask or drop sensitive fields |
| File handling | Path traversal (`../`), unrestricted upload types | Normalize paths, store outside webroot, check type |

## Output format

```
Secure review: <scope> — <N> findings

🔴 Critical — SQL injection in AnimalRepository.search (line 48)
   Source: GET /animals?name=  →  sink: createNativeQuery("..." + name)
   → Use a bind parameter:  query.setParameter("name", name)
```

Finish with what was reviewed and what was not (files, generated code, dependencies).

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
