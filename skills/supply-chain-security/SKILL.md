---
name: supply-chain-security
description: Use when asked about software supply chain security, SBOMs (CycloneDX, SPDX), artifact or image signing (Sigstore, cosign), build provenance, SLSA levels, dependency pinning, typosquatting, or trusting third-party packages and registries.
---

# Supply Chain Security

You ship everything you depend on. Prove what's inside, where it came from, and that nobody changed it.

## The three proofs

| Proof | Question | How |
|---|---|---|
| **Inventory** | What's inside? | SBOM per release (CycloneDX or SPDX) |
| **Integrity** | Was it changed? | Signatures (cosign/Sigstore, GPG), checksums, digest pinning |
| **Provenance** | Who built it, from what? | SLSA provenance attestation from CI |

## Procedure

1. **Assess the current level** with the checklist below; report the SLSA build level the project realistically meets today.
2. **Recommend the next step only**, not a jump to SLSA L3 on day one.
3. **Give the exact commands** for the toolchain in use.

## Checklist

- **Sources**: dependencies come through an internal proxy/registry (Artifactory, Nexus), not directly from the internet
- **Pinning**: lockfiles committed (`package-lock.json`, `poetry.lock`, Maven versions fixed, no `LATEST`/ranges); images pinned by digest
- **New packages**: checked for typosquatting, maintainer count, age, download volume and install scripts before adoption
- **SBOM**: generated in CI on every release and stored with the artifact
  - Maven: `mvn org.cyclonedx:cyclonedx-maven-plugin:makeAggregateBom`
  - Any image or folder: `syft <image> -o cyclonedx-json > sbom.json`
- **Signing**: images and artifacts signed in CI, verified before deploy
  - `cosign sign --yes <registry>/<image>@<digest>`
  - `cosign verify --certificate-identity <ci-identity> --certificate-oidc-issuer <issuer> <image>`
- **Provenance**: CI emits an attestation (e.g. GitHub `actions/attest-build-provenance`, GitLab SLSA provenance)
- **Build isolation**: ephemeral runners, no long-lived credentials, build steps can't modify the pipeline definition
- **Admission control**: the cluster rejects unsigned images (Kyverno, Sigstore policy-controller)

## Output format

```
Supply chain: current ≈ SLSA L1 → target L2

✅ Lockfiles committed, internal registry used
❌ No SBOM            → add cyclonedx plugin to the release job
❌ Images unsigned    → cosign sign in CI + Kyverno verify policy
```

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
