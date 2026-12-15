resource "azurerm_eventhub_namespace" "streaming" {
  name                = var.eventhub_namespace_name
  location            = azurerm_resource_group.main.location
  resource_group_name = azurerm_resource_group.main.name

  sku      = "Standard"
  capacity = 1

  auto_inflate_enabled = false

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

resource "azurerm_eventhub" "ecommerce_events" {
  name         = "ecommerce-events"
  namespace_id = azurerm_eventhub_namespace.streaming.id

  partition_count   = 2
  message_retention = 1
}

# Least-privilege SAS policies: Producer can send; Consumer can listen.
resource "azurerm_eventhub_authorization_rule" "producer" {
  name                = "producer-policy"
  namespace_name      = azurerm_eventhub_namespace.streaming.name
  eventhub_name       = azurerm_eventhub.ecommerce_events.name
  resource_group_name = azurerm_resource_group.main.name

  send   = true
  listen = false
  manage = false
}

resource "azurerm_eventhub_authorization_rule" "consumer" {
  name                = "consumer-policy"
  namespace_name      = azurerm_eventhub_namespace.streaming.name
  eventhub_name       = azurerm_eventhub.ecommerce_events.name
  resource_group_name = azurerm_resource_group.main.name

  send   = false
  listen = true
  manage = false
}
