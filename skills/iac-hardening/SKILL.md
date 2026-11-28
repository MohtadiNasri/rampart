---
name: iac-hardening
description: Use when writing or reviewing Terraform, OpenTofu, Pulumi, CloudFormation, Ansible playbooks or roles, or Linux server configuration (RHEL, Ubuntu) for security, or when asked to apply CIS benchmarks or harden a server.
---

# IaC & Server Hardening

Infrastructure as code means misconfiguration as code. Catch it in the merge request, not in production.

## Golden rule

**Least privilege, encrypted everywhere, nothing public that doesn't have to be.**

## Terraform / OpenTofu / CloudFormation

- No public storage buckets or blobs; block public access at account level
- No `0.0.0.0/0` ingress on SSH, RDP, databases or admin ports
- No wildcard IAM (`"Action": "*"`, `"Resource": "*"`)
- Encryption at rest (KMS) and in transit (TLS) enabled; key rotation on
- Logging enabled: CloudTrail / Activity Log, VPC flow logs, bucket access logs
- State remote, encrypted and locked; no secrets in `.tfvars` or outputs (mark `sensitive = true`)
- Providers and modules pinned to versions
- Scan: `checkov -d .`, `tfsec .` or `trivy config .`

## Ansible

- Secrets in **Ansible Vault**; `no_log: true` on tasks that handle them
- Modules over `shell:`/`command:`; tasks idempotent (`changed_when`)
- `become` only where needed; roles and collections pinned
- Lint: `ansible-lint`

## Linux servers (CIS-oriented)

- SSH: `PermitRootLogin no`, `PasswordAuthentication no`, key-based auth, `AllowGroups`
- **SELinux enforcing** (RHEL) / AppArmor (Ubuntu); never "fix" by disabling it
- Firewall on (firewalld / nftables), default deny inbound
- Automatic security updates (`dnf-automatic`, `unattended-upgrades`) or a patching window
- `auditd` running; logs shipped off-host
- Unused services and packages removed; no world-writable files in system paths
- Check: `oscap xccdf eval --profile cis ...` (OpenSCAP) or Lynis

## Output format

Findings with file and line, severity, and a **fixed snippet** ready to paste. When an Ansible task can fix a server finding, give the task.

## Report

- **Start with one summary line:** what was checked and how many findings per severity.
- **Point every finding to its location:** `file:line`, resource name or endpoint.
- **End with "Next steps":** the 3 actions to take first, in order, each with a rough effort (minutes, hours, days).
- **Save the full report** to `security-reports/<YYYY-MM-DD>-<skill-name>.md` (create the folder) and tell the user the path.
- **Keep reports out of git:** reports can contain sensitive details. In a git repository, if `.gitignore` doesn't already list `security-reports/`, add that line (create `.gitignore` if there is none) and tell the user you did. Never commit a report.
