# AWS E-commerce Lakehouse

**Target platform:** Amazon Web Services  
**Workloads:** Batch + Streaming  
**Processing:** Databricks on AWS, Apache Spark, and Delta Lake  
**Infrastructure:** Terraform  
**Delivery:** GitHub Actions CI/CD (planned)  
**Status:** Planned. There is no AWS code in this repository yet.

## Business scenario

Implement the same fictional e-commerce analytical platform as the Azure project. Reuse shared synthetic source data and contracts so the cloud implementations can be compared fairly.

## Target services

| Capability | Candidate service |
|---|---|
| Object storage | Amazon S3 |
| Batch scheduling / orchestration | EventBridge and/or Step Functions |
| Event ingestion | Kinesis Data Streams |
| Managed delivery to storage | Kinesis Data Firehose |
| Distributed processing | Databricks on AWS |
| Table format / Lakehouse | Delta Lake |
| Governance | Unity Catalog; Glue Catalog / Lake Formation where appropriate |
| Identity and permissions | IAM |
| Encryption | AWS KMS |
| Secrets | AWS Secrets Manager |
| Monitoring | CloudWatch / CloudTrail |
| Infrastructure | Terraform AWS provider |
| CI/CD | GitHub Actions with OIDC |
| Analytics consumption | Databricks SQL and/or Athena / Redshift |

Service selection may change as integration, pricing, and operational constraints are validated.

## Environments

Target lifecycle: DEV → HML → PRD, with separate configuration, IAM boundaries, and Terraform state. Initially provision DEV only. HML and PRD are configuration targets unless the budget supports dedicated environments.

## Validation and evidence

For each implemented capability, add architecture diagrams, Terraform plan/apply evidence with sensitive values removed, job and pipeline configuration, test results, monitoring evidence, recovery scenarios, and cost/teardown notes.

## Databricks edition constraint

Validate workspace edition, cloud account integration, storage access, and authentication requirements before implementing cross-account S3 access. Do not assume Free Edition provides the same capabilities as a Databricks workspace deployed in an AWS account.

## Current status

This README describes the target design. The project will follow the same folder layout as the [Azure project](../azure-ecommerce-lakehouse/README.md). Services are not represented as deployed until implementation evidence is added.
