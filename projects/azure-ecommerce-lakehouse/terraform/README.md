# Azure Terraform

Terraform is the source of truth for provisioned Azure infrastructure.

## Planned structure

- `bootstrap/`: bootstrap resources for remote state, created in a controlled one-time process.
- `modules/`: reusable modules for selected Azure services.
- `environments/dev/`, `pre/`, `prd/`: environment-specific root configurations and variables.

## Engineering requirements

- Pin Terraform and provider versions.
- Use remote state in Azure Blob Storage with locking and appropriate access controls.
- Keep state isolated per environment.
- Use variables and outputs; do not hardcode secrets.
- Use managed identity or federated credentials where supported.
- Run `fmt`, `validate`, security checks, and `plan` in CI.
- Require approval for higher environments.
- Document cost estimates and teardown impact before apply/destroy.

No cloud resource should be provisioned until the estimated cost and cleanup procedure are understood.
