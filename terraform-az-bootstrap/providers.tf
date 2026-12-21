# Azure Resource Manager provider.
# Authentication is obtained from the Azure CLI / environment used to run Terraform.
# Version constraints live in versions.tf, aligned with the environment stacks.
provider "azurerm" {
  features {}
}
