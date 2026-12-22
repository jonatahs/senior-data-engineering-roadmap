output "resource_group_name" {
  value = azurerm_resource_group.main.name
}

output "storage_account_name" {
  value = module.storage.name
}

output "data_factory_name" {
  value = module.data_factory.name
}

output "eventhub_namespace_name" {
  value = module.event_hubs.namespace_name
}

output "eventhub_name" {
  value = module.event_hubs.eventhub_name
}

# null when Databricks access is disabled.
output "databricks_workspace_url" {
  value = one(module.databricks_access[*].workspace_url)
}