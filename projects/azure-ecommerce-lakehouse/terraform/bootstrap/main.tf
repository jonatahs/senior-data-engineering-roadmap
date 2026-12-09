resource "azurerm_resource_group" "terraform_state" {
  name     = "rg-ecommerce-tfstate"
  location = var.location
  tags     = var.tags
}
resource "azurerm_storage_account" "terraform_state" {
  name                     = "stecotf${var.name_suffix}"
  resource_group_name      = azurerm_resource_group.terraform_state.name
  location                 = azurerm_resource_group.terraform_state.location
  account_tier             = "Standard"
  account_kind             = "StorageV2"
  account_replication_type = "LRS"

  https_traffic_only_enabled      = true
  min_tls_version                 = "TLS1_2"
  allow_nested_items_to_be_public = false
  public_network_access_enabled   = true

  blob_properties {
    versioning_enabled = true
    delete_retention_policy {
      days = 7
    }
    container_delete_retention_policy {
      days = 7
    }
  }

  tags = var.tags

  lifecycle {
    prevent_destroy = true
  }
}
resource "azurerm_storage_container" "terraform_state" {
  name                  = "tfstate"
  storage_account_id    = azurerm_storage_account.terraform_state.id
  container_access_type = "private"
  lifecycle {
    prevent_destroy = true
  }
}
resource "azurerm_role_assignment" "terraform_state_access" {
  scope                = azurerm_storage_container.terraform_state.id
  role_definition_name = "Storage Blob Data Contributor"
  principal_id         = data.azurerm_client_config.current.object_id
  description          = "Allow the signed-in Terraform operator to read and write the remote Terraform state."
}
