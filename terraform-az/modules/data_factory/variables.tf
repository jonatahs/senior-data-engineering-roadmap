variable "data_factory_name" {
  description = "Globally unique Azure Data Factory name."
  type        = string
}
variable "resource_group_name" {
  description = "Resource group where Data Factory is created."
  type        = string
}
variable "location" {
  description = "Azure region."
  type        = string
}
variable "storage_account_id" {
  description = "ADLS Gen2 storage account ID that the Data Factory identity can read and write."
  type        = string
}
variable "tags" {
  description = "Tags applied to Data Factory."
  type        = map(string)
  default     = {}
}