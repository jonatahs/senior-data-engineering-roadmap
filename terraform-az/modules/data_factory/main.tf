# ADF with system-assigned managed identity (no storage keys).
resource "azurerm_data_factory" "main" {
  name                = var.data_factory_name
  location            = var.location
  resource_group_name = var.resource_group_name

  identity {
    type = "SystemAssigned"
  }

  tags = var.tags
}

# RBAC scoped to the lake storage account only.
resource "azurerm_role_assignment" "adf_datalake" {
  scope                = var.storage_account_id
  role_definition_name = "Storage Blob Data Contributor"
  principal_id         = azurerm_data_factory.main.identity[0].principal_id

  skip_service_principal_aad_check = true
}