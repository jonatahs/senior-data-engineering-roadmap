resource "azurerm_resource_group" "lakehouse" {
  name     = "rg-ecommerce-dev"
  location = var.location
  tags     = var.tags
}
resource "azurerm_storage_account" "lakehouse" {
  name                     = "stecomdev${var.name_suffix}"
  resource_group_name      = azurerm_resource_group.lakehouse.name
  location                 = azurerm_resource_group.lakehouse.location
  account_tier             = "Standard"
  account_kind             = "StorageV2"
  account_replication_type = "LRS"

  is_hns_enabled                   = true
  https_traffic_only_enabled       = true
  min_tls_version                  = "TLS1_2"
  allow_nested_items_to_be_public  = false
  public_network_access_enabled    = true
  shared_access_key_enabled        = false
  default_to_oauth_authentication  = true

  tags = var.tags
}
resource "azurerm_role_assignment" "lakehouse_data_access" {
  scope                = azurerm_storage_account.lakehouse.id
  role_definition_name = "Storage Blob Data Contributor"
  principal_id         = data.azurerm_client_config.current.object_id
  description          = "Allow the signed-in DEV operator to manage lakehouse filesystems and data."
}
resource "azurerm_storage_data_lake_gen2_filesystem" "zones" {
  for_each           = var.filesystem_names
  name               = each.value
  storage_account_id = azurerm_storage_account.lakehouse.id
  depends_on         = [azurerm_role_assignment.lakehouse_data_access]
}
