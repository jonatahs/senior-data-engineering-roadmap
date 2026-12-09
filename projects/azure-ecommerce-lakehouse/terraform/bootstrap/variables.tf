variable "subscription_id" {
  description = "Azure subscription ID used for the bootstrap deployment."
  type        = string
  validation {
    condition     = can(regex("^[0-9a-fA-F-]{36}$", var.subscription_id))
    error_message = "subscription_id must be a valid UUID."
  }
}
variable "location" {
  description = "Azure region for the Terraform state resources."
  type        = string
  default     = "brazilsouth"
}
variable "name_suffix" {
  description = "Six lowercase alphanumeric characters for the globally unique storage account name."
  type        = string
  validation {
    condition     = can(regex("^[a-z0-9]{6}$", var.name_suffix))
    error_message = "name_suffix must contain exactly six lowercase letters or numbers."
  }
}
variable "tags" {
  description = "Tags applied to bootstrap resources."
  type        = map(string)
  default = {
    project      = "ecommerce-lakehouse"
    environment  = "shared"
    managed_by   = "terraform"
    workload     = "terraform-state"
    cost_purpose = "learning"
  }
}
