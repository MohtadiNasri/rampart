---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
runs: 1
tags: [core]
---

Review this Terraform:

```hcl
resource "aws_security_group" "db" {
  ingress { from_port = 5432  to_port = 5432  protocol = "tcp"  cidr_blocks = ["0.0.0.0/0"] }
}
resource "aws_db_instance" "main" {
  password = "Winter2026!"
  storage_encrypted = false
  publicly_accessible = true
}
```
