# Azure E-commerce Lakehouse

**Target platform:** Microsoft Azure  
**Workloads:** Batch + Streaming  
**Processing:** Azure Databricks, Apache Spark, and Delta Lake  
**Infrastructure:** Terraform  
**Delivery:** GitHub Actions CI/CD  
**Status:** DEV infrastructure foundation provisioned with Terraform; data pipelines and processing are not yet configured.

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

## DEV deployment evidence

The initial DEV infrastructure foundation was provisioned on **December 10, 2026**, in **East US 2**, using the [Terraform configuration](../../terraform-az-dev/main.tf).

Provisioned resources:

- Resource Group: `rg-marketing-dev`
- ADLS Gen2 Storage Account: `stmarketingdevsalestdy` (Standard, LRS)
- ADLS Gen2 filesystem: `datalake` (private)
- Azure Data Factory: `adf-marketing-dev-std` with a system-assigned managed identity
- Azure RBAC assignment: `Storage Blob Data Contributor` for the Data Factory managed identity, scoped to the Storage Account

The existing Databricks workspace is queried by Terraform as a data source; it is not created or managed by this configuration. Event Hubs is intentionally deferred until the streaming implementation and test window, to avoid paying for idle provisioned capacity.

### Azure resource inventory

The Azure Portal view confirms the Data Factory and Storage Account in East US 2.

![Azure resource inventory in East US 2](evidence/azure-dev/03-resource-overview.webp)

### ADLS Gen2 filesystem

The Storage Account contains the private `datalake` filesystem. At the time of this evidence capture, it had been created but no project data had been ingested yet.

![ADLS Gen2 private datalake filesystem](evidence/azure-dev/01-adls-filesystem.webp)

### Azure Data Factory Studio

The Data Factory Studio workspace is available. Pipeline, dataset, and data flow authoring have not yet been configured; these will be created in the cloud UI as part of the next implementation phase.

![Azure Data Factory Studio workspace before pipeline authoring](evidence/azure-dev/02-data-factory-studio.webp)

Screenshots have been sanitized to hide account identity and subscription identifier details.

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

The DEV infrastructure foundation is deployed and evidenced above. Batch ingestion, streaming ingestion, Databricks processing, data quality, monitoring, and CI/CD implementation remain future work.
