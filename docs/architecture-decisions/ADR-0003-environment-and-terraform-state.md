# ADR-0003 — Environment Lifecycle and Terraform State Isolation

- **Status:** Accepted as initial delivery policy
- **Date:** 2026-12-08

## Context

The portfolio targets DEV, PRE, and PRD to demonstrate controlled promotion. Running three full cloud environments continuously could create unnecessary cost and operational overhead.

## Decision

- Implement and provision DEV first.
- Maintain distinct environment configurations and Terraform state boundaries for DEV, PRE, and PRD.
- Keep PRE and PRD unprovisioned until needed and budget-approved.
- Store remote state in an appropriate protected backend (Azure Blob Storage for Azure; versioned S3 backend with native locking for AWS).
- Review plans before apply; require approval for higher environments.
- Document bootstrap, recovery, teardown, and access boundaries.

The exact account/subscription/workspace isolation level will be selected based on practical constraints and cost before implementation.

## Consequences

- The codebase demonstrates multi-environment design without requiring three always-on environments.
- State and credentials are not committed to Git.
- Promotion and approval flows can be validated initially with DEV and simulated PRE/PRD plans.

## Update (2026-12-22)

- The middle environment is named **HML** in the code. "PRE" in this record means the same environment.
- DEV, HML and PRD were provisioned once from the same modules to validate the design, then destroyed to control cost. See the [Terraform README](../../projects/azure-ecommerce-lakehouse/terraform/README.md).
- Remote state on Azure is implemented, with one key per environment. Approval through CI/CD is designed but not implemented.
