# Test inputs

Deliberately insecure files for testing each Rampart skill. **Do not fix them**: they are the demo.
All keys, hosts and names are fake.

| File | Skill it exercises |
|---|---|
| `vulnerable.gitlab-ci.yml` | ci-pipeline-audit, secret-sweep |
| `app/AnimalController.java` | secure-code-review |
| `scan/trivy-report.json` | dependency-triage |
| `supply-chain/pom.xml` | supply-chain-security |
| `Dockerfile`, `k8s/deployment.yaml` | container-k8s-hardening |
| `terraform/main.tf`, `ansible/webserver.yml` | iac-hardening |
| `cloud/iam-export.json` | cloud-iam-review |
| `design/feature-brief.md` | threat-modeling |
| `api/openapi.yaml` | dast-api-testing |
| `logging/logback.xml` | logging-detection |
| `incident/alert.txt` | incident-response |
| `compliance/practices.md` | compliance-mapping |
| `pentest/raw-notes.md` | pentest-report |

See [TESTING.md](../TESTING.md) for the prompt to use with each file.
