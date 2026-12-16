# Azure Resource Manager provider.
# Authentication is obtained from the Azure CLI / environment used to run Terraform.
# The features block is required by the AzureRM provider.
provider "azurerm" {
  features {}
}
