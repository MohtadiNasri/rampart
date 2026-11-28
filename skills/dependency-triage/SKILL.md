---
name: dependency-triage
description: Use when given vulnerability scanner output (Trivy, Grype, JFrog Xray, OWASP Dependency-Check, Snyk, npm/pip audit, SonarQube) or a list of CVEs and asked what to fix first, or when a security gate is failing on dependencies.
---

# Dependency Triage

A CVSS score says how bad a flaw *could* be. Triage decides how bad it *is here*.

## Golden rule

**Rank by real exposure, not by raw score.** A reachable High beats an unreachable Critical.

## Procedure

1. **Normalize.** One row per (package, version, CVE). Merge duplicates found by several scanners.
2. **Score each row on four questions:**
   - **Exploited?** Is it in the CISA KEV catalog, or has a public exploit? Check when web access exists; otherwise mark "unknown", never guess.
   - **Reachable?** Is the vulnerable function or feature used by this code? Search the code for the import or call.
   - **Exposed?** Is the component internet-facing, internal-only, or build/test-only?
   - **Fixable?** Is there a fixed version, and is it a patch, minor or major upgrade?
3. **Assign a priority:**

| Priority | Rule | Deadline |
|---|---|---|
| P0 | Exploited **and** reachable or exposed | Now |
| P1 | Critical/High **and** reachable | ≤ 7 days |
| P2 | Critical/High, reachability unknown | ≤ 30 days |
| P3 | Not reachable, test-only, or Medium/Low | Next upgrade cycle |

4. **Group fixes.** One dependency upgrade often closes many CVEs: report upgrades, not just CVEs.
5. **Flag accepted risk** explicitly: what, why, and a review date.

## Output format

```
CVE triage: <N> findings → <U> upgrades

P0  log4j-core 2.14.1 → 2.17.1   closes CVE-2021-44228 (+2)
    Exploited (KEV), reachable: used in AuditLogger.java
P3  junit 4.12 → 4.13.1          test scope only
```

Close with the **upgrade command** for the build tool in use (Maven, Gradle, npm, pip) and a reminder to re-run the scanner to confirm.
