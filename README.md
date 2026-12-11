# Cloud Data Engineering Portfolio

**Two end-to-end analytical platform projects: Microsoft Azure and AWS.**

This repository is a hands-on engineering portfolio focused on designing, implementing, operating, and documenting production-inspired data platforms. The two projects use the same e-commerce business scenario so their architectures, engineering decisions, operational characteristics, and cloud trade-offs can be compared.

> **Project status:** Azure DEV infrastructure foundation is provisioned and documented. Batch ingestion, streaming, Databricks processing, and the AWS implementation are still in progress.

## Portfolio objectives

- Build an analytical Lakehouse on Azure and another on AWS.
- Implement batch ingestion and streaming/event ingestion in both clouds.
- Use Databricks and Delta Lake for distributed processing and Medallion architecture.
- Provision cloud infrastructure with Terraform (Infrastructure as Code).
- Separate DEV, PRE, and PRD configuration and promotion paths.
- Implement CI/CD with GitHub Actions and federated identity (OIDC) where supported.
- Apply security, data quality, observability, resilience, and cost controls.
- Publish architecture diagrams, implementation notes, test evidence, and operational runbooks.

## Projects

| Project | Scope | Status |
|---|---|---|
| [Azure E-commerce Lakehouse](projects/azure-ecommerce-lakehouse/README.md) | ADF, ADLS Gen2, Event Hubs, Databricks, Delta Lake, Terraform, CI/CD | **DEV infrastructure deployed**; data pipelines in progress |
| [AWS E-commerce Lakehouse](projects/aws-ecommerce-lakehouse/README.md) | S3, Kinesis, EventBridge, Databricks, Delta Lake, Terraform, CI/CD | Architecture / planned |

## Azure DEV — deployment evidence

The first Azure DEV infrastructure foundation was provisioned with Terraform in **East US 2**.

**Provisioned resources:**
- Azure Resource Group: `rg-marketing-dev`
- ADLS Gen2 Storage Account: `stmarketingdevsalestdy` (Standard, LRS)
- ADLS Gen2 filesystem: `datalake` (private)
- Azure Data Factory: `adf-marketing-dev-std` with a system-assigned managed identity
- Azure RBAC: `Storage Blob Data Contributor` assigned to the Data Factory identity at the Storage Account scope

The existing Databricks workspace is only queried as a Terraform data source; it is not created by this configuration. Event Hubs is intentionally deferred until the streaming implementation and test window to avoid idle capacity charges.

### Azure resource inventory

![Azure DEV resource inventory in East US 2](projects/azure-ecommerce-lakehouse/evidence/azure-dev/03-resource-overview.webp)

### ADLS Gen2 filesystem

The private `datalake` filesystem has been created. Data ingestion has not yet been run.

![Private ADLS Gen2 datalake filesystem](projects/azure-ecommerce-lakehouse/evidence/azure-dev/01-adls-filesystem.webp)

### Azure Data Factory Studio

The Data Factory Studio workspace is provisioned and ready for authoring. Pipelines and datasets have not yet been configured.

![Azure Data Factory Studio before pipeline authoring](projects/azure-ecommerce-lakehouse/evidence/azure-dev/02-data-factory-studio.webp)

See the [Azure project documentation](projects/azure-ecommerce-lakehouse/README.md) and [Terraform configuration](terraform-az-dev/main.tf) for details. Screenshots have been sanitized to hide account identity and subscription identifier details.

## Shared engineering assets

- [Synthetic data generator](shared/data-generator/README.md)
- [Data contracts and schemas](shared/data-contracts/README.md)
- [Common schemas](shared/schemas/README.md)
- [Shared documentation](shared/documentation/README.md)

## Reference architecture

Both implementations follow the same logical data lifecycle:

1. **Sources:** synthetic e-commerce customers, products, orders, payments, and order events.
2. **Ingestion:** scheduled batch ingestion and event-driven/streaming ingestion.
3. **Storage:** cloud object storage with separate landing and curated zones.
4. **Processing:** Databricks, Apache Spark, and Delta Lake.
5. **Lakehouse:** Bronze, Silver, and Gold layers.
6. **Consumption:** SQL analytics, dimensional models, and Power BI-compatible outputs.
7. **Platform:** Terraform, CI/CD, identity, secrets, monitoring, tests, and cost controls.

The cloud-specific implementation details and trade-offs are documented independently in each project.

## Environment strategy

The target lifecycle is **DEV → PRE → PRD**.

- Each environment has its own configuration, variables, access boundaries, and Terraform state.
- Deployment to PRE and PRD requires validation and approval.
- The initial implementation prioritizes DEV. PRE and PRD can remain declared but unprovisioned until needed, to avoid unnecessary cloud costs.
- Separate workspaces, subscriptions/accounts, or equivalent isolation will be evaluated against practical constraints and budget.

## Important Databricks note

Databricks Free Edition is useful for learning and validating supported notebook, Spark, and SQL concepts. It must not be assumed to provide the same cloud-account integration, networking, storage configuration, or workspace administration capabilities as a cloud-provisioned Databricks workspace. Each project will document the exact edition, integration path, and limitations before provisioning.

## Repository structure

```text
projects/
  azure-ecommerce-lakehouse/
  aws-ecommerce-lakehouse/
shared/
  data-generator/
  data-contracts/
  schemas/
  documentation/
terraform-az-dev/
```

Each project contains its own architecture, infrastructure, ingestion, Databricks, quality, tests, CI/CD, monitoring, security, and operational documentation.

## Engineering principles

- Infrastructure as Code and reviewable changes.
- Least privilege and federated authentication where possible.
- No secrets, customer data, or private corporate material in Git.
- Idempotent processing, replayability, and explicit failure handling.
- Data quality and tests treated as part of the pipeline.
- Observable workloads with documented operational signals.
- Cost-aware provisioning and teardown.
- Architecture decisions documented with alternatives and trade-offs.

## Cost and security disclaimer

This is an educational portfolio. Cloud services, Databricks workspaces, streaming services, networking, logs, and storage can incur charges. Resources should be provisioned deliberately, monitored, and destroyed when no longer required. Never commit credentials, tokens, private keys, connection strings, or real customer data.

## Author

**Jonathan Sales** — Data Engineering portfolio focused on Azure, AWS, Databricks, distributed processing, and Infrastructure as Code.
