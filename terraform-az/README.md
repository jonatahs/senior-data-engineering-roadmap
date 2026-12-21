# Azure Infrastructure (multi-environment)

Terraform layout for the Azure E-commerce Lakehouse across DEV, HML and PRD.

```
terraform-az/
├── modules/                 # what is deployed (written once)
│   ├── storage/             # ADLS Gen2 account + datalake filesystem
│   ├── data_factory/        # Azure Data Factory + managed identity + RBAC
│   ├── event_hubs/          # Event Hubs namespace, hub and SAS rules
│   └── databricks_access/   # existing Databricks workspace lookup + ADLS RBAC
└── envs/                    # where it is deployed (only values differ)
    ├── dev/                 # state key: dev.tfstate
    ├── hml/                 # state key: hml.tfstate
    └── prd/                 # state key: prd.tfstate
```

## Design decisions

- **Modules vs environments.** Modules hold the resource definitions. Each environment calls the same modules with its own names and sizes, so DEV, HML and PRD cannot drift apart.
- **One state per environment.** Every environment has its own key in the remote state container created by [`terraform-az-bootstrap`](../terraform-az-bootstrap/). A mistake in one environment never touches another.
- **Resource group in the environment.** A single resource gains nothing from a module, so each environment declares its own resource group.
- **Shared Databricks workspace (cost trade-off).** All environments reference the same pre-existing Databricks workspace to keep study costs low. In a production setup each environment would have its own workspace.
- **Cost control.** HML and PRD are validated with `terraform plan` and only applied when needed.

## Migration status

The current DEV infrastructure still lives in [`terraform-az-dev`](../terraform-az-dev/). It will be removed once `envs/dev` produces an equivalent plan.
