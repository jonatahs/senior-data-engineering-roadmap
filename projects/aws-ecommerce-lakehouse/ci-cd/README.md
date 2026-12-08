# AWS CI/CD

Target: GitHub Actions using OIDC federation to assume a dedicated IAM role.

Pipeline stages:
1. Lint and format checks.
2. Unit and data-contract tests.
3. Terraform fmt, validate, security scan, and plan.
4. Package/deploy data and Databricks assets.
5. Deploy DEV and validate.
6. Approval and promotion to PRE / PRD.

Document trust policy conditions, least privilege, branch protection, environment approvals, rollback, and evidence.
