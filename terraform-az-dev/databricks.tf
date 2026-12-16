# The Databricks workspace is managed outside this Terraform state.
# This data source only reads its metadata; it does not create or destroy it.
data "azurerm_databricks_workspace" "existing" {
  name                = "dtbrick-sales-stdy"
  resource_group_name = "resource-group-sales"
}

# Reuse the Access Connector already associated with the Databricks workspace.
# It is managed outside this Terraform state and must not be recreated here.
data "azurerm_databricks_access_connector" "existing" {
  name                = "unity-catalog-access-connector"
  resource_group_name = "dtbrick-sales-stdy"
}
