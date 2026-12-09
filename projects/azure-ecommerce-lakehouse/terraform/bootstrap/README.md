# Azure Terraform Bootstrap

This root creates the remote backend used by the Azure DEV/PRE/PRD Terraform roots.

## Why bootstrap is separate

A remote backend must exist before another Terraform root can store state in it. The bootstrap therefore starts with the default local backend. Its local state file must be backed up securely and must never be committed. The DEV root uses Azure Blob Storage after the bootstrap resources exist.

The bootstrap creates:
- A dedicated resource group for Terraform state.
- A Standard StorageV2 account with LRS redundancy.
- A private blob container named tfstate.
- Storage Blob Data Contributor for the signed-in operator at the container scope.

The state account enables blob versioning, seven-day blob/container soft delete, TLS 1.2 minimum, and disables anonymous container access. Public network access remains enabled for this learning environment so your workstation can reach the endpoint; access still requires authentication.

The state account and container have Terraform prevent_destroy protection. Do not remove this protection or delete the state backend during routine cleanup.

## Prerequisites

- Terraform 1.17.3.
- Azure CLI authenticated with az login.
- ARM_SUBSCRIPTION_ID set to the selected subscription.
- Microsoft.Resources and Microsoft.Storage providers registered.
- Permission to create resources and assign Azure RBAC roles (Owner or an equivalent role).

Set the subscription for this PowerShell session:

~~~powershell
$env:ARM_SUBSCRIPTION_ID = az account show --query id -o tsv
~~~

## Initialize and review

From this directory:

~~~powershell
Copy-Item terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars: set your subscription_id and a unique six-character lowercase/digit name_suffix.

terraform init
terraform fmt -check
terraform validate
terraform plan -out bootstrap.tfplan
~~~

Review the plan carefully. It should contain only the state resource group, state storage account, private tfstate container, and the current operator role assignment. init, fmt, validate, and plan do not create cloud resources.

Only apply after explicitly reviewing and approving the plan:

~~~powershell
terraform apply bootstrap.tfplan
~~~

Keep terraform.tfstate and terraform.tfstate.backup in a secure location. Do not commit them. The bootstrap state stays local because it manages the storage account that hosts the other roots' remote state. Back it up securely and retain it for future backend changes.

## Configure the DEV remote backend

After bootstrap has been applied and the role assignment has propagated, copy the output storage account name into the DEV backend.hcl file. Use:

~~~hcl
storage_account_name = "stecotf<your-six-character-suffix>"
container_name       = "tfstate"
key                  = "azure/dev/terraform.tfstate"
use_azuread_auth     = true
use_cli              = true
~~~

The backend authenticates with Microsoft Entra ID through your pre-authenticated Azure CLI session; it does not require a storage access key. Azure Blob Storage provides native state locking and consistency checks.

Initialize the DEV root with:

~~~powershell
terraform -chdir=../environments/dev init -backend-config=backend.hcl
~~~

The operator must have Storage Blob Data Contributor on the state container. If backend initialization returns an authorization error immediately after bootstrap, allow Azure RBAC propagation and retry.

## Recovery and teardown

- Back up the local bootstrap state before changing backend resources.
- Do not delete the state account or container while any environment uses it.
- To retire the backend, first migrate or archive every environment state, then deliberately remove the prevent_destroy guards in a reviewed change.
- Bootstrap is not part of every DEV deployment.
