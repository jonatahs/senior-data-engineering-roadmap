variable "subscription_id" {
  description = "Azure subscription ID used for DEV."
  type        = string
  validation {
    condition     = can(regex("^[0-9a-fA-F-]{36}$", var.subscription_id))
    error_message = "subscription_id must be a valid UUID."
  }
}
variable "location" {
  description = "Azure region for DEV resources."
  type        = string
  default     = "brazilsouth"
}
variable "name_suffix" {
  description = "Six lowercase alphanumeric characters for the globally unique DEV storage account name."
  type        = string
  validation {
    condition     = can(regex("^[a-z0-9]{6}$", var.name_suffix))
    error_message = "name_suffix must contain exactly six lowercase letters or numbers."
  }
}
variable "filesystem_names" {
  description = "Private ADLS Gen2 filesystems for the lakehouse zones."
  type        = set(string)
  default     = ["landing", "bronze", "silver", "gold", "quarantine"]
}
variable "tags" {
  description = "Tags applied to DEV resources."
  type        = map(string)
  default = {
    project      = "ecommerce-lakehouse"
    environment  = "dev"
    managed_by   = "terraform"
    cost_purpose = "learning"
  }
}
