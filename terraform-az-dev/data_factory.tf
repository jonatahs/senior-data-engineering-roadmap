resource "azurerm_data_factory" "main" {
  name                = "adf-marketing-dev-std"
  location            = azurerm_resource_group.main.location
  resource_group_name = azurerm_resource_group.main.name

  identity {
    type = "SystemAssigned"
  }

  tags = {
    environment = "dev"
    project     = "marketing-intelligence"
    managed_by  = "terraform"
  }
}

resource "azurerm_role_assignment" "adf_datalake" {
  scope                = azurerm_storage_account.datalake.id
  role_definition_name = "Storage Blob Data Contributor"
  principal_id         = azurerm_data_factory.main.identity[0].principal_id

  skip_service_principal_aad_check = true
}
