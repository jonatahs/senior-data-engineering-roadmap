# Azure CI/CD

Target: GitHub Actions with federated identity (OIDC) for Azure authentication where supported.

Pipeline stages:
1. Lint and format checks.
2. Unit and data-contract tests.
3. Terraform fmt, validate, security scan, and plan.
4. Package/deploy pipeline and Databricks assets.
5. Deploy DEV; validate.
6. Approval and promotion to PRE / PRD.

Document branch protection, environment approvals, permissions, rollback, and deployment evidence.
