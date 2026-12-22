output "id" {
  description = "Data Factory resource ID."
  value       = azurerm_data_factory.main.id
}
output "name" {
  description = "Data Factory name."
  value       = azurerm_data_factory.main.name
}
output "principal_id" {
  description = "Object ID of the Data Factory managed identity."
  value       = azurerm_data_factory.main.identity[0].principal_id
}