# AWS Terraform

Terraform is the source of truth for provisioned AWS infrastructure.

## Planned structure

- `bootstrap/`: controlled creation of the S3 remote backend and locking prerequisites.
- `modules/`: reusable AWS infrastructure modules.
- `environments/dev/`, `pre/`, `prd/`: separate root configurations and state.

## Engineering requirements

- Pin Terraform and provider versions.
- Use a versioned, encrypted S3 backend with native state locking (`use_lockfile`).
- Keep state isolated per environment.
- Apply least-privilege IAM and OIDC for CI/CD.
- Use variables and outputs; never commit credentials.
- Run formatting, validation, security checks, and plan in CI.
- Require approval for higher environments.
- Document cost estimates and teardown impact before apply/destroy.
