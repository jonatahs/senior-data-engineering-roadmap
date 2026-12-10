terraform {
  required_version = ">= 1.17.3, < 1.18.0"

  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "= 5.16.0"
    }
  }
}

provider "azurerm" {
  features {}
}

# ==================================================
# 1. RESOURCE GROUP
# ==================================================

resource "azurerm_resource_group" "main" {
  name     = "rg-marketing-dev"
  location = "East US 2"
}

# ==================================================
# 2. STORAGE ACCOUNT - ADLS GEN2
# ==================================================

resource "azurerm_storage_account" "datalake" {
  name                = "stmarketingdevsalestdy"
  resource_group_name = azurerm_resource_group.main.name
  location            = azurerm_resource_group.main.location

  account_kind             = "StorageV2"
  account_tier             = "Standard"
  account_replication_type = "LRS"

  is_hns_enabled                  = true
  https_traffic_only_enabled      = true
  min_tls_version                 = "TLS1_2"
  allow_nested_items_to_be_public = false
}

# ==================================================
# 3. ADLS GEN2 FILESYSTEM
# ==================================================

resource "azurerm_storage_data_lake_gen2_filesystem" "datalake" {
  name               = "datalake"
  storage_account_id = azurerm_storage_account.datalake.id
}

# ==================================================
# 4. AZURE DATA FACTORY
# ==================================================

resource "azurerm_data_factory" "main" {
  name                = "adf-marketing-dev-std"
  location            = azurerm_resource_group.main.location
  resource_group_name = azurerm_resource_group.main.name

  identity {
    type = "SystemAssigned"
  }

  tags = {
    environment = "dev"
    project     = "marketing-intelligence"
  }
}

# ==================================================
# 5. RBAC - DATA FACTORY ACCESS TO ADLS
# ==================================================

resource "azurerm_role_assignment" "adf_datalake" {
  scope                = azurerm_storage_account.datalake.id
  role_definition_name = "Storage Blob Data Contributor"
  principal_id         = azurerm_data_factory.main.identity[0].principal_id

  skip_service_principal_aad_check = true
}

# ==================================================
# 6. EXISTING AZURE DATABRICKS WORKSPACE
# ==================================================

data "azurerm_databricks_workspace" "existing" {
  name                = "dtbrick-sales-stdy"
  resource_group_name = "resource-group-sales"
}
