---
name: container-k8s-hardening
description: Use when writing or reviewing a Dockerfile, Containerfile, container image, Kubernetes manifest, Helm chart or Kustomize overlay for security, or when asked to harden a container, pod, namespace or cluster workload.
---

# Container & Kubernetes Hardening

A container is not a security boundary by default. Make it one.

## Golden rule

**Non-root, read-only, no extra capabilities, nothing in the image that doesn't run.**

## Dockerfile checklist

- Minimal, pinned base (distroless, `-slim`, UBI-minimal) by version or digest
- Multi-stage build: JDK/compilers/build tools stay out of the final image
- `USER` with a fixed non-root UID (e.g. `10001`)
- No secrets in `ARG`, `ENV`, or copied files; use `--mount=type=secret`
- `.dockerignore` excludes `.git`, `.env`, `target/`, keys
- `HEALTHCHECK` defined; one process per container
- Scan the result: `trivy image <image>` (hand findings to `dependency-triage`)

## Kubernetes checklist

```yaml
securityContext:              # pod + container
  runAsNonRoot: true
  runAsUser: 10001
  allowPrivilegeEscalation: false
  readOnlyRootFilesystem: true
  capabilities: { drop: ["ALL"] }
  seccompProfile: { type: RuntimeDefault }
```

- No `privileged`, `hostNetwork`, `hostPID`, `hostPath`
- CPU/memory **requests and limits** on every container
- Dedicated ServiceAccount, `automountServiceAccountToken: false` unless needed; RBAC with no `*` verbs or resources
- **NetworkPolicy**: default-deny per namespace, then allow what's needed
- Secrets from an external store (Vault, External Secrets, Sealed Secrets), never plain in Git
- Namespace labeled for **Pod Security Admission** `restricted`
- Images from the internal registry, signed and verified (see `supply-chain-security`)
- Liveness/readiness probes set

## Procedure

1. Run the checklist line by line; when available, also run `hadolint`, `trivy config`, `kube-linter` or `kubescape` and merge results.
2. Give each finding a line reference and a **ready-to-paste fixed snippet**.
3. Note in one line what is already done well.

## Output format

```
Hardening: deployment.yaml — 5 findings

🟠 High — container can escalate privileges (line 22)
   → add under securityContext:  allowPrivilegeEscalation: false
```

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
