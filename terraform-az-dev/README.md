# Azure DEV Infrastructure

Terraform configuration for the Azure E-commerce Lakehouse DEV environment.

## Structure

- `versions.tf`: Terraform and provider version constraints.
- `backend.tf`: remote state in Azure Blob Storage (key `dev.tfstate`).
- `providers.tf`: AzureRM provider configuration.
- `variables.tf` / `terraform.tfvars`: environment inputs.
- `resource_group.tf`: resource group.
- `storage.tf`: ADLS Gen2 account and filesystem.
- `data_factory.tf`: Azure Data Factory and ADLS RBAC assignment.
- `databricks.tf`: read-only lookup of the existing Databricks workspace and Access Connector.
- `databricks_access.tf`: grants the existing Access Connector identity data-plane access to the DEV ADLS Gen2 account.
- `event_hubs.tf`: Event Hubs namespace, hub, and least-privilege SAS authorization rules.
- `outputs.tf`: non-sensitive resource identifiers.

## Databricks and ADLS integration

The Databricks workspace and its Access Connector are pre-existing resources managed outside this Terraform state. Terraform only reads their metadata.

The `databricks_adls` role assignment grants the Access Connector's managed identity the `Storage Blob Data Contributor` role at the DEV Storage Account scope. This enables Databricks workloads using that identity to read and write the lake data. The role assignment is created and destroyed with this DEV infrastructure.

This configuration does not create Unity Catalog storage credentials or external locations, configure Databricks secret scopes, or distribute Event Hubs connection strings. Those integrations are handled separately after the workspace's current Unity Catalog state and the secret-delivery approach are verified.

## Usage

Run commands from this directory.

1. Initialize providers:

   `terraform init`

2. Format and validate:

   `terraform fmt -recursive`

   `terraform validate`

3. Review the proposed changes:

   `terraform plan -var="eventhub_namespace_name=YOUR_NAMESPACE_NAME"`

4. Apply only after reviewing the plan:

   `terraform apply -var="eventhub_namespace_name=YOUR_NAMESPACE_NAME"`

## State and secrets

State is stored remotely in Azure Blob Storage (`rg-tfstate` / `sttfstatemktstdy` / container `tfstate`, key `dev.tfstate`), created by [`terraform-az-bootstrap`](../terraform-az-bootstrap/). The storage account has blob versioning, soft delete, and no public access. Never commit local `.tfstate` files.

SAS authorization-rule attributes include generated credentials and can be stored in Terraform state. Protect the state accordingly. Do not expose keys or connection strings in outputs, logs, commits, or notebooks. Databricks Secret Scope synchronization is a separate integration and is not performed by this configuration.

## Environment scope

This directory currently represents DEV. HML and PRD should have independent state and environment-specific inputs; promote shared modules only when there is a concrete reuse requirement.
