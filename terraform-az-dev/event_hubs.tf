# Event Hubs namespace: managed streaming endpoint for incoming events.
# Databricks connects to this namespace through the Kafka-compatible endpoint
# exposed by Azure Event Hubs (SASL_SSL on port 9093).
resource "azurerm_eventhub_namespace" "streaming" {
  name                = var.eventhub_namespace_name
  location            = azurerm_resource_group.main.location
  resource_group_name = azurerm_resource_group.main.name

  # Standard tier supports the Kafka endpoint used by the Spark streaming consumer.
  # Capacity is kept small for this low-volume DEV learning workload.
  sku      = "Standard"
  capacity = 1

  # Keep automatic scaling disabled to make DEV costs predictable.
  auto_inflate_enabled = false

  # Transport and network/authentication settings.
  minimum_tls_version           = "1.2"
  public_network_access_enabled = true
  local_authentication_enabled  = true

  tags = {
    environment = "dev"
    project     = "marketing-intelligence"
    workload    = "streaming"
    managed_by  = "terraform"
  }
}

# Event Hub: logical stream/topic to which the producer publishes events and
# from which the Databricks Structured Streaming job consumes.
resource "azurerm_eventhub" "ecommerce_events" {
  name         = "ecommerce-events"
  namespace_id = azurerm_eventhub_namespace.streaming.id

  # Partitions provide parallelism; one-day retention is sufficient for DEV.
  partition_count   = 2
  message_retention = 1
}

# Producer SAS policy: send-only access follows the principle of least privilege.
# The producer can publish events but cannot consume or manage the Event Hub.
resource "azurerm_eventhub_authorization_rule" "producer" {
  name                = "producer-policy"
  namespace_name      = azurerm_eventhub_namespace.streaming.name
  eventhub_name       = azurerm_eventhub.ecommerce_events.name
  resource_group_name = azurerm_resource_group.main.name

  send   = true
  listen = false
  manage = false
}

# Consumer SAS policy: listen-only access for the Databricks Kafka consumer.
# The consumer can read events but cannot publish or manage the Event Hub.
resource "azurerm_eventhub_authorization_rule" "consumer" {
  name                = "consumer-policy"
  namespace_name      = azurerm_eventhub_namespace.streaming.name
  eventhub_name       = azurerm_eventhub.ecommerce_events.name
  resource_group_name = azurerm_resource_group.main.name

  send   = false
  listen = true
  manage = false
}
