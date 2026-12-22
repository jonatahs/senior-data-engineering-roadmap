# Azure Infrastructure (multi-environment)

Terraform layout for the Azure E-commerce Lakehouse across three environments: **DEV**, **HML** (homologation / pre-production) and **PRD**.

```
terraform/
├── bootstrap/               # remote state storage (applied once, local state)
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

## How it works

```mermaid
flowchart LR
    subgraph code["One codebase (Git)"]
        M["modules/<br/>storage · data_factory<br/>event_hubs · databricks_access"]
    end

    M --> D["envs/dev<br/>environment = dev"]
    M --> H["envs/hml<br/>environment = hml"]
    M --> P["envs/prd<br/>environment = prd"]

    subgraph state["Remote state (bootstrap)"]
        SD[("dev.tfstate")]
        SH[("hml.tfstate")]
        SP[("prd.tfstate")]
    end

    D --> SD
    H --> SH
    P --> SP

    D --> RD["rg-marketing-dev"]
    H --> RH["rg-marketing-hml"]
    P --> RP["rg-marketing-prd"]
```

- **One codebase.** Resource definitions live only in `modules/`. Each environment folder only sets names and calls the same modules, so DEV, HML and PRD cannot drift apart.
- **Same shape everywhere.** Each environment folder differs only in `environment` (in `main.tf`) and the state `key` (in `backend.tf`). Names follow `<type>-marketing-<env>-std`, for example `rg-marketing-hml` and `adf-marketing-prd-std`.
- **One state per environment.** Each environment has its own key in the remote state container created by [`bootstrap/`](bootstrap/README.md). A `destroy` in HML can never touch PRD.

## Promoting a change: DEV → HML → PRD

A change is never made directly in HML or PRD. It is written once, in a module, and promoted through the environments in order.

```mermaid
flowchart LR
    A["Change a module<br/>(feature branch)"] --> B["DEV<br/>plan + apply"]
    B --> C{"Works in DEV?"}
    C -- no --> A
    C -- yes --> E["Pull request<br/>review + merge to main"]
    E --> F["HML<br/>plan + apply"]
    F --> G{"Validated in HML?"}
    G -- no --> A
    G -- yes --> H["PRD<br/>plan + review + apply"]
```

### Implemented today: manual promotion

There is no Terraform workflow in this repository yet. Promotion is done by hand, running the same commands in each environment folder, in order:

```
# 1. DEV: test the change
cd projects/azure-ecommerce-lakehouse/terraform/envs/dev
terraform init
terraform plan
terraform apply

# 2. HML: after the change is reviewed and merged to main
cd ../hml
terraform init
terraform plan        # expect only the change that was tested in DEV
terraform apply

# 3. PRD: after validation in HML
cd ../prd
terraform init
terraform plan        # review carefully before applying
terraform apply
```

Each `plan` is reviewed before `apply`. Because all environments use the same modules, the HML and PRD plans should show the same change that was already tested in DEV.

### Planned: CI/CD with GitHub Actions

The next step automates the same flow. **This is a design and is not implemented yet.**

```mermaid
flowchart LR
    PR["Pull request"] --> PL["terraform plan<br/>dev · hml · prd<br/>result posted on the PR"]
    PL --> MG["Merge to main"]
    MG --> AH["apply HML<br/>(automatic)"]
    AH --> AP{"Manual approval<br/>(GitHub Environment prd)"}
    AP --> APP["apply PRD"]
```

| Stage | Trigger | What runs |
| --- | --- | --- |
| Plan | Pull request | `terraform fmt -check`, `validate` and `plan` for every environment, with the plan shown on the PR |
| HML | Merge to `main` | `terraform apply` in `envs/hml` |
| PRD | Approval by a required reviewer | `terraform apply` in `envs/prd` |

Planned security model:

- **No stored passwords (OIDC).** GitHub Actions signs in to Azure with short-lived OpenID Connect tokens. A user-assigned managed identity trusts only pull requests from this repository and the GitHub Environments `dev`, `hml` and `prd`. There is no client secret to leak or rotate.
- **Least privilege.** The identity can manage resources but can only grant the `Storage Blob Data Contributor` role (enforced by an Azure ABAC condition), which is the only role assignment the modules create.
- **Approval gate.** The `prd` GitHub Environment requires a manual approval before the apply job starts.
- **Lives in the bootstrap stack.** The identity is kept with the remote state, so it survives when environments are destroyed and recreated.

## Design decisions

- **Resource group in the environment.** A single resource gains nothing from a module, so each environment declares its own resource group.
- **PRD has the same size as DEV and HML.** This is a study project, so PRD keeps the low-cost settings (LRS storage, 1 throughput unit, 1-day retention). In a real company PRD would use ZRS/GRS storage, more Event Hubs throughput and longer retention. The modules already expose `replication_type`, `capacity`, `partition_count` and `message_retention` for that.
- **Shared Databricks workspace (cost trade-off).** All environments use the same pre-existing workspace (`dtbrick-sales-stdy`). Each environment grants the workspace's Access Connector access to its own storage account only. Isolation between environments inside Databricks is planned through one Unity Catalog catalog per environment. In a production setup each environment would usually have its own workspace. Set `enable_databricks_access = false` when the workspace does not exist.
- **Cost control.** Environments are created for study sessions and destroyed afterwards (`terraform destroy` in each environment folder). Event Hubs Standard is billed per hour even when idle.

## Pause and resume a study session

**Pause**

1. Stop the streaming query in Databricks and terminate the cluster.
2. Run `terraform plan -destroy` in the environment folder and review every resource listed.
3. Run `terraform destroy`.

**Resume**

1. Check the active subscription (`az account show`) and run `terraform plan`.
2. Apply only after reviewing the plan.
3. If Event Hubs was recreated, the old connection strings no longer work. Copy the new ones from the `producer-policy` and `consumer-policy` SAS rules to the Databricks Secret Scope.
4. Start the cluster, run the consumer notebook, then the producer.

The Secret Scope and the notebooks survive a `destroy` because this configuration does not manage them.

## State and secrets

Never edit, delete or commit `terraform.tfstate`, plan files or `.tfvars`. SAS rule attributes include generated credentials that are stored in the state, so the state storage must stay private.
