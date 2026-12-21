# Resource Group
resource "azurerm_resource_group" "tfstate" {
  name     = "rg-tfstate"
  location = "East US 2"

  lifecycle {
    prevent_destroy = true
  }
}

# Storage Account
resource "azurerm_storage_account" "tfstate" {
  name                     = "sttfstatemktstdy"
  resource_group_name      = azurerm_resource_group.tfstate.name
  location                 = azurerm_resource_group.tfstate.location
  account_tier             = "Standard"
  account_replication_type = "LRS"
  min_tls_version          = "TLS1_2"

  allow_nested_items_to_be_public = false

  blob_properties {
    versioning_enabled = true

    delete_retention_policy {
      days = 7
    }
  }

  lifecycle {
    prevent_destroy = true
  }
}

# Container
resource "azurerm_storage_container" "tfstate" {
  name                  = "tfstate"
  storage_account_id    = azurerm_storage_account.tfstate.id
  container_access_type = "private"
}