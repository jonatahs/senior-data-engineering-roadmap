# Defines the Terraform CLI and provider versions used by this project.
# Pinning the AzureRM provider avoids unexpected infrastructure changes caused
# by a provider upgrade between local runs or CI/CD executions.
terraform {
  required_version = ">= 1.17.3, < 1.18.0"

  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "= 5.16.0"
    }
  }
}
