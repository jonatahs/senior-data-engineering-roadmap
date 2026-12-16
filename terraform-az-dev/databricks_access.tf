# Allow the existing Databricks Access Connector identity to read and write
# data in the DEV ADLS Gen2 account.
resource "azurerm_role_assignment" "databricks_adls" {
  scope                = azurerm_storage_account.datalake.id
  role_definition_name = "Storage Blob Data Contributor"

  principal_id = data.azurerm_databricks_access_connector.existing.identity[0].principal_id

  skip_service_principal_aad_check = true
}
