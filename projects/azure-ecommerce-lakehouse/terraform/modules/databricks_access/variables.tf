variable "workspace_name" {
  description = "Name of the existing Databricks workspace."
  type        = string
}
variable "workspace_resource_group_name" {
  description = "Resource group of the existing Databricks workspace."
  type        = string
}
variable "access_connector_name" {
  description = "Name of the existing Databricks Access Connector (Unity Catalog identity)."
  type        = string
}
variable "access_connector_resource_group_name" {
  description = "Resource group of the existing Access Connector."
  type        = string
}
variable "storage_account_id" {
  description = "ADLS Gen2 storage account ID the Access Connector identity can read and write."
  type        = string
}