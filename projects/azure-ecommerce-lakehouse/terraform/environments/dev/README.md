# Azure DEV Environment

This Terraform root provisions the first Azure Lakehouse foundation:

- rg-ecommerce-dev.
- A Standard StorageV2 account with ADLS Gen2 hierarchical namespace enabled.
- Private filesystems: landing, bronze, silver, gold, and quarantine.
- Microsoft Entra ID access for the signed-in operator through Storage Blob Data Contributor.

## Safety and cost scope

This root deliberately excludes Databricks, Event Hubs, networking, Key Vault, and monitoring. It is the smallest foundation needed to start landing and organizing the synthetic data.

The storage account uses LRS, TLS 1.2 or higher, blocks anonymous access, disables Shared Key authorization, and defaults to OAuth. Public network access remains enabled for workstation-based labs; the filesystems are private and require authenticated access. Restrict network access further in a later security phase.

## Local setup

1. Complete the one-time process in the bootstrap README.
2. Set ARM_SUBSCRIPTION_ID from the selected Azure CLI subscription.
3. Copy terraform.tfvars.example to terraform.tfvars and set your subscription ID, Azure region, and unique six-character lowercase/digit name_suffix.
4. Copy backend.hcl.example to backend.hcl and replace the sample state account name with the name output by bootstrap.

From this directory:

~~~powershell
terraform init -backend-config=backend.hcl
terraform fmt -check
terraform validate
terraform plan -out dev.tfplan
~~~

Review the plan and cost implications before any apply. This repository change does not apply or create Azure resources.

## State isolation

The remote backend key is azure/dev/terraform.tfstate. PRE and PRD must use separate state keys, resource groups, configuration, and deployment permissions. Do not use Terraform workspaces as the only isolation boundary.

Do not commit terraform.tfvars, backend.hcl, .terraform/, state files, or plan files.
