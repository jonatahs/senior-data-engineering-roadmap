# Existing Databricks workspace (read-only lookup). Shared by all
# environments and kept outside their lifecycle (cost trade-off).
data "azurerm_databricks_workspace" "existing" {
  name                = var.workspace_name
  resource_group_name = var.workspace_resource_group_name
}

# Existing Access Connector: its managed identity is used by Unity
# Catalog to access external storage.
data "azurerm_databricks_access_connector" "existing" {
  name                = var.access_connector_name
  resource_group_name = var.access_connector_resource_group_name
}

# RBAC scoped to this environment's lake storage only.
resource "azurerm_role_assignment" "databricks_adls" {
  scope                = var.storage_account_id
  role_definition_name = "Storage Blob Data Contributor"
  principal_id         = data.azurerm_databricks_access_connector.existing.identity[0].principal_id

  skip_service_principal_aad_check = true
}