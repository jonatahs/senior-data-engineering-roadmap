# Terraform Remote State Bootstrap

Creates the Azure resources that store the Terraform remote state for every environment (DEV, HML, PRD).

## What it creates

| Resource | Name | Notes |
| --- | --- | --- |
| Resource group | `rg-tfstate` | Separate from environment resource groups, so destroying an environment never removes its state. |
| Storage account | `sttfstatemktstdy` | Standard LRS, TLS 1.2, no public blob access, blob versioning and 7-day soft delete. |
| Blob container | `tfstate` | Private. Each environment uses its own key, e.g. `dev.tfstate`. |

The resource group and storage account use `prevent_destroy` to avoid accidental deletion of state history.

## Why this stack uses local state

Terraform cannot store its state in a backend that it is still creating (chicken-and-egg problem). This stack is therefore applied once, with local state, before any environment stack. Its local `terraform.tfstate` is never committed.

## Usage

Run once, from this directory:

```
terraform init
terraform plan
terraform apply
```

After that, each environment stack points to this storage through its `backend.tf` (see [`envs/dev/backend.tf`](../envs/dev/backend.tf)) and is initialized with `terraform init`.
