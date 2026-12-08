# AWS E-commerce Lakehouse

**Target platform:** Amazon Web Services  
**Workloads:** Batch + Streaming  
**Processing:** Databricks on AWS, Apache Spark, and Delta Lake  
**Infrastructure:** Terraform  
**Delivery:** GitHub Actions CI/CD  
**Status:** Architecture / planned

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

## Architecture and implementation areas

- [Architecture](architecture/README.md)
- [Terraform and infrastructure](terraform/README.md)
- [Batch ingestion](ingestion/batch/README.md)
- [Streaming ingestion](ingestion/streaming/README.md)
- [Databricks and Lakehouse](databricks/README.md)
- [Data quality](data-quality/README.md)
- [Testing](tests/README.md)
- [CI/CD](ci-cd/README.md)
- [Monitoring and operations](monitoring/README.md)
- [Security](security/README.md)
- [Cost management](cost-management/README.md)

## Environments

Target lifecycle: DEV → PRE → PRD, with separate configuration, IAM boundaries, and Terraform state. Initially provision DEV only. PRE and PRD are configuration targets unless the budget supports dedicated environments.

## Validation and evidence

For each implemented capability, add architecture diagrams, Terraform plan/apply evidence with sensitive values removed, job and pipeline configuration, test results, monitoring evidence, recovery scenarios, and cost/teardown notes.

## Databricks edition constraint

Validate workspace edition, cloud account integration, storage access, and authentication requirements before implementing cross-account S3 access. Do not assume Free Edition provides the same capabilities as a Databricks workspace deployed in an AWS account.

## Current status

This README describes the target design. Services are not represented as deployed until implementation evidence is added.
