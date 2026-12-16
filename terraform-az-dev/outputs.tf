output "resource_group_name" {
  description = "Name of the DEV resource group."
  value       = azurerm_resource_group.main.name
}

output "storage_account_name" {
  description = "Name of the ADLS Gen2 storage account."
  value       = azurerm_storage_account.datalake.name
}

output "eventhub_namespace_name" {
  description = "Name of the Event Hubs namespace."
  value       = azurerm_eventhub_namespace.streaming.name
}

output "eventhub_name" {
  description = "Name of the streaming Event Hub."
  value       = azurerm_eventhub.ecommerce_events.name
}

output "databricks_access_connector_id" {
  description = "Resource ID of the existing Databricks Access Connector."
  value       = data.azurerm_databricks_access_connector.existing.id
}

# Do not output SAS keys or connection strings.
