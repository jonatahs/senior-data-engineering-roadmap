# The Databricks workspace is managed outside this Terraform state.
# This data source only reads its metadata; it does not create or destroy it.
data "azurerm_databricks_workspace" "existing" {
  name                = "dtbrick-sales-stdy"
  resource_group_name = "resource-group-sales"
}
