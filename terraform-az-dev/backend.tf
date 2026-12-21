terraform {
  backend "azurerm" {
    resource_group_name  = "rg-tfstate"
    storage_account_name = "sttfstatemktstdy"
    container_name       = "tfstate"
    key                  = "dev.tfstate"
  }
}
