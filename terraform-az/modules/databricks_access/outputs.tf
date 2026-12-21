output "workspace_id" {
  description = "Resource ID of the existing Databricks workspace."
  value       = data.azurerm_databricks_workspace.existing.id
}
output "workspace_url" {
  description = "Databricks workspace URL (used later by Databricks Asset Bundles)."
  value       = data.azurerm_databricks_workspace.existing.workspace_url
}
output "access_connector_id" {
  description = "Resource ID of the existing Databricks Access Connector."
  value       = data.azurerm_databricks_access_connector.existing.id
}