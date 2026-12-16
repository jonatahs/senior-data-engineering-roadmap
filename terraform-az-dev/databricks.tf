# Existing Azure Databricks workspace.
# This is a data source (read-only lookup), not a managed resource: Terraform
# must not create or destroy the workspace because it is shared/preserved
# outside this DEV infrastructure lifecycle.
data "azurerm_databricks_workspace" "existing" {
  name                = "dtbrick-sales-stdy"
  resource_group_name = "resource-group-sales"
}

# Existing Access Connector associated with the Databricks environment.
# Its system-assigned managed identity is the Azure identity used by Unity
# Catalog to access external cloud storage. We look it up instead of creating
# a second connector or taking ownership of the existing one.
data "azurerm_databricks_access_connector" "existing" {
  name                = "unity-catalog-access-connector"
  resource_group_name = "dtbrick-sales-stdy"
}
