# AWS PRD Environment

Environment-specific Terraform root configuration for **PRD**.

Keep account/role assumptions, variables, backend state, and deployment permissions separated from other environments. Never commit secrets or state files.

Provisioning policy: Configuration target; do not provision continuously unless explicitly required and budget-approved.
