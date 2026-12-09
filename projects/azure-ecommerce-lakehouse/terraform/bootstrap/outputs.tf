output "state_resource_group_name" {
  description = "Resource group containing the remote Terraform state account."
  value       = azurerm_resource_group.terraform_state.name
}
output "state_storage_account_name" {
  description = "Storage account name for environment backend configuration."
  value       = azurerm_storage_account.terraform_state.name
}
output "state_container_name" {
  description = "Private blob container used for remote state."
  value       = azurerm_storage_container.terraform_state.name
}
output "dev_state_key" {
  description = "Suggested remote state key for Azure DEV."
  value       = "azure/dev/terraform.tfstate"
}
