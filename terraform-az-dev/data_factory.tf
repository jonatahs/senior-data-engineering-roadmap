# Azure Data Factory (ADF) retained for the batch-ingestion part of the project.
# A system-assigned managed identity gives ADF an Azure AD identity without
# storing a storage account key in pipeline configuration.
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

# Data-plane RBAC: allows the ADF managed identity to read/write lake data.
# Scope is limited to this Storage Account instead of the whole subscription.
resource "azurerm_role_assignment" "adf_datalake" {
  scope                = azurerm_storage_account.datalake.id
  role_definition_name = "Storage Blob Data Contributor"
  principal_id         = azurerm_data_factory.main.identity[0].principal_id

  # The identity is created with ADF; skip the extra Entra ID lookup that can
  # otherwise fail temporarily while the new service principal propagates.
  skip_service_principal_aad_check = true
}
