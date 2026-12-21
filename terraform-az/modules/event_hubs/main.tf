# Event Hubs namespace: managed streaming endpoint for incoming events.
# Databricks connects to this namespace through the Kafka-compatible endpoint
# exposed by Azure Event Hubs (SASL_SSL on port 9093).
resource "azurerm_eventhub_namespace" "streaming" {
  name                = var.namespace_name
  location            = var.location
  resource_group_name = var.resource_group_name

  # Standard tier supports the Kafka endpoint used by the Spark streaming consumer.
  # Capacity (throughput units) is set per environment.
  sku      = "Standard"
  capacity = var.capacity

  # Keep automatic scaling disabled to make costs predictable.
  auto_inflate_enabled = false

  # Transport and network/authentication settings.
  minimum_tls_version           = "1.2"
  public_network_access_enabled = true
  local_authentication_enabled  = true

  tags = var.tags
}

# Event Hub: logical stream/topic to which the producer publishes events and
# from which the Databricks Structured Streaming job consumes.
resource "azurerm_eventhub" "ecommerce_events" {
  name         = var.eventhub_name
  namespace_id = azurerm_eventhub_namespace.streaming.id

  # Partitions provide parallelism; retention is set per environment.
  partition_count   = var.partition_count
  message_retention = var.message_retention
}

# Producer SAS policy: send-only access (least privilege).
resource "azurerm_eventhub_authorization_rule" "producer" {
  name                = "producer-policy"
  namespace_name      = azurerm_eventhub_namespace.streaming.name
  eventhub_name       = azurerm_eventhub.ecommerce_events.name
  resource_group_name = var.resource_group_name

  send   = true
  listen = false
  manage = false
}

# Consumer SAS policy: listen-only access for the Databricks Kafka consumer.
resource "azurerm_eventhub_authorization_rule" "consumer" {
  name                = "consumer-policy"
  namespace_name      = azurerm_eventhub_namespace.streaming.name
  eventhub_name       = azurerm_eventhub.ecommerce_events.name
  resource_group_name = var.resource_group_name

  send   = false
  listen = true
  manage = false
}