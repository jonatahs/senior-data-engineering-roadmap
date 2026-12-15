# Azure DEV Infrastructure

Terraform configuration for the Azure E-commerce Lakehouse DEV environment.

## Structure

- `versions.tf`: Terraform and provider version constraints.
- `providers.tf`: AzureRM provider configuration.
- `variables.tf` / `terraform.tfvars`: environment inputs.
- `resource_group.tf`: resource group.
- `storage.tf`: ADLS Gen2 account and filesystem.
- `data_factory.tf`: Azure Data Factory and ADLS RBAC assignment.
- `databricks.tf`: lookup of the existing Databricks workspace (not managed here).
- `event_hubs.tf`: Event Hubs namespace, hub, and least-privilege SAS authorization rules.
- `outputs.tf`: non-sensitive resource identifiers.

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

The current project uses a local Terraform state. Keep `terraform.tfstate` private and never commit it. For team or CI/CD usage, migrate deliberately to an Azure Blob remote backend with restricted RBAC, blob versioning, and recovery protections.

SAS authorization-rule attributes include generated credentials and can be stored in Terraform state. Protect the state accordingly. Do not expose keys or connection strings in outputs, logs, commits, or notebooks. Databricks Secret Scope synchronization is a separate integration and is not performed by this configuration.

## Environment scope

This directory currently represents DEV. HML and PRD should have independent state and environment-specific inputs; promote shared modules only when there is a concrete reuse requirement.
