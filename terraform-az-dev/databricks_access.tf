# Databricks -> ADLS Gen2 permission.
# Grant the existing Access Connector managed identity permission to read,
# create, update, and delete lake data for the DEV Storage Account.
resource "azurerm_role_assignment" "databricks_adls" {
  # RBAC scope is restricted to this project's Storage Account.
  scope                = azurerm_storage_account.datalake.id
  role_definition_name = "Storage Blob Data Contributor"

  # Resolve the principal ID from the existing Access Connector identity.
  principal_id = data.azurerm_databricks_access_connector.existing.identity[0].principal_id

  # Avoid transient Entra ID service-principal lookup failures for managed identities.
  skip_service_principal_aad_check = true
}
