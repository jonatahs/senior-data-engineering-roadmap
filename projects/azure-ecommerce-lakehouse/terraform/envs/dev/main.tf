locals {
  environment = "dev"
  location    = "East US 2"

  # Naming convention: <type>-marketing-<env>-std. Storage accounts allow only
  # lowercase letters and numbers, so they use a compact form.
  resource_group_name  = "rg-marketing-${local.environment}"
  storage_account_name = "stmarketing${local.environment}salestdy"
  data_factory_name    = "adf-marketing-${local.environment}-std"
  eventhub_namespace   = "evhns-marketing-${local.environment}-std"

  # Shared Databricks workspace (cost trade-off, see terraform-az/README.md).
  databricks_workspace_name      = "dtbrick-sales-stdy"
  databricks_workspace_rg        = "resource-group-sales"
  databricks_access_connector    = "unity-catalog-access-connector"
  databricks_access_connector_rg = "dtbrick-sales-stdy"

  tags = {
    environment = local.environment
    project     = "marketing-intelligence"
    managed_by  = "terraform"
  }
}

# Resource group: one per environment, so each one can be torn down on its own.
resource "azurerm_resource_group" "main" {
  name     = local.resource_group_name
  location = local.location
  tags     = local.tags
}

module "storage" {
  source = "../../modules/storage"

  storage_account_name = local.storage_account_name
  resource_group_name  = azurerm_resource_group.main.name
  location             = azurerm_resource_group.main.location
  tags                 = local.tags
}

module "data_factory" {
  source = "../../modules/data_factory"

  data_factory_name   = local.data_factory_name
  resource_group_name = azurerm_resource_group.main.name
  location            = azurerm_resource_group.main.location
  storage_account_id  = module.storage.id
  tags                = local.tags
}

module "event_hubs" {
  source = "../../modules/event_hubs"

  namespace_name      = local.eventhub_namespace
  resource_group_name = azurerm_resource_group.main.name
  location            = azurerm_resource_group.main.location
  tags                = merge(local.tags, { workload = "streaming" })
}

module "databricks_access" {
  source = "../../modules/databricks_access"
  count  = var.enable_databricks_access ? 1 : 0

  workspace_name                       = local.databricks_workspace_name
  workspace_resource_group_name        = local.databricks_workspace_rg
  access_connector_name                = local.databricks_access_connector
  access_connector_resource_group_name = local.databricks_access_connector_rg
  storage_account_id                   = module.storage.id
}