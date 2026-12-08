# Azure E-commerce Lakehouse

**Target platform:** Microsoft Azure  
**Workloads:** Batch + Streaming  
**Processing:** Azure Databricks, Apache Spark, and Delta Lake  
**Infrastructure:** Terraform  
**Delivery:** GitHub Actions CI/CD  
**Status:** Requirements and conceptual design documented; implementation not yet deployed.

## Project definition

Build an analytical platform for a fictional e-commerce company. The platform ingests customers, products, orders, payments, shipments, and order lifecycle events. It transforms raw data into curated analytical datasets and makes them available for reporting.

Start with the [business requirements](requirements/README.md) and [logical data model](data-model/README.md). Metric definitions are in [business metrics](data-model/business-metrics.md).

## Target services

| Capability | Candidate service |
|---|---|
| Batch orchestration | Azure Data Factory |
| Object storage | Azure Data Lake Storage Gen2 |
| Event ingestion | Azure Event Hubs |
| Distributed processing | Azure Databricks |
| Table format / Lakehouse | Delta Lake |
| Governance | Unity Catalog |
| Secrets and keys | Azure Key Vault |
| Identity and access | Microsoft Entra ID / Azure RBAC |
| Monitoring | Azure Monitor / Log Analytics |
| Infrastructure | Terraform AzureRM provider |
| CI/CD | GitHub Actions with OIDC where supported |
| Analytics consumption | Databricks SQL and/or Power BI |

Service selection may change as constraints, pricing, and integration support are validated.

## Architecture and implementation areas

- [Business requirements](requirements/README.md)
- [Logical data model](data-model/README.md)
- [Business metrics](data-model/business-metrics.md)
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

Target lifecycle: DEV → PRE → PRD. Each environment will have separate configuration and Terraform state. The initial build will prioritize DEV; PRE and PRD will be designed but not necessarily provisioned continuously.

## Validation and evidence

For each implemented capability, add:
- Architecture diagram and data flow.
- Terraform plan/apply evidence with sensitive values removed.
- Pipeline and job configuration.
- Test results and sample outputs using synthetic data.
- Monitoring evidence and failure/recovery scenarios.
- Cost notes and teardown instructions.

## Databricks edition constraint

Validate workspace edition and supported authentication/storage integration before implementing cloud-to-Databricks access. Do not assume Free Edition has the same capabilities as a cloud-provisioned workspace.

## Current status

This page describes requirements and a conceptual target design. Services are not represented as deployed until implementation evidence is added.
