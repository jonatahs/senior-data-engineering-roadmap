output "resource_group_name" {
  description = "DEV resource group."
  value       = azurerm_resource_group.lakehouse.name
}
output "storage_account_name" {
  description = "ADLS Gen2 storage account name."
  value       = azurerm_storage_account.lakehouse.name
}
output "storage_account_dfs_endpoint" {
  description = "ADLS Gen2 DFS endpoint."
  value       = azurerm_storage_account.lakehouse.primary_dfs_endpoint
}
output "filesystem_names" {
  description = "Private ADLS Gen2 filesystems for landing, bronze, silver, gold, and quarantine."
  value       = sort(keys(azurerm_storage_data_lake_gen2_filesystem.zones))
}
