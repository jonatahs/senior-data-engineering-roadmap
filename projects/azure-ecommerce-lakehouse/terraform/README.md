# Azure Terraform

Terraform is the source of truth for provisioned Azure infrastructure.

## Current implementation

- Bootstrap: one-time creation of a dedicated remote state account, private state container, and least-privilege data-plane role assignment.
- DEV: Resource Group, ADLS Gen2 StorageV2 account, and private landing, bronze, silver, gold, and quarantine filesystems.
- Modules: reusable modules will be extracted as patterns stabilize.

## State strategy

The bootstrap root uses local state because it creates the account that hosts remote state. Keep its state securely backed up and out of Git. The DEV root uses the AzureRM Blob backend with Microsoft Entra ID via Azure CLI for local development. Azure Blob Storage supplies native locking and consistency checks.

The backend state key for DEV is azure/dev/terraform.tfstate. PRE and PRD will receive separate state keys, resource groups, configuration, and deployment permissions.

## Standards

- Terraform version: >= 1.17.3, < 1.18.0.
- AzureRM provider: pinned to 5.16.0 (current provider baseline when this scaffold was authored).
- Resource providers are not auto-registered by Terraform; register required providers explicitly.
- No credentials, local state, plan files, or local variable files in Git.
- Require terraform fmt, terraform validate, and reviewed terraform plan before apply.
- Review costs and teardown impact before provisioning. The initial DEV root excludes Databricks, Event Hubs, networking, Key Vault, and monitoring.

No cloud resources are provisioned by CI. Apply operations remain a deliberate local action after plan review.
