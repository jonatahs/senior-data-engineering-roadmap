output "namespace_id" {
  description = "Event Hubs namespace resource ID."
  value       = azurerm_eventhub_namespace.streaming.id
}
output "namespace_name" {
  description = "Event Hubs namespace name (Kafka bootstrap: <name>.servicebus.windows.net:9093)."
  value       = azurerm_eventhub_namespace.streaming.name
}
output "eventhub_name" {
  description = "Event Hub (topic) name."
  value       = azurerm_eventhub.ecommerce_events.name
}