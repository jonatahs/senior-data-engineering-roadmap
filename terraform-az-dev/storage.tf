# ADLS Gen2 storage account used as the lake storage layer.
# Hierarchical namespace (HNS) enables the Data Lake Storage Gen2 filesystem
# semantics required by analytics workloads such as Spark and Delta Lake.
resource "azurerm_storage_account" "datalake" {
  name                = "stmarketingdevsalestdy"
  resource_group_name = azurerm_resource_group.main.name
  location            = azurerm_resource_group.main.location

  # Standard / LRS keeps this DEV learning environment relatively economical.
  account_kind             = "StorageV2"
  account_tier             = "Standard"
  account_replication_type = "LRS"

  # Security and Data Lake settings:
  is_hns_enabled                  = true
  https_traffic_only_enabled      = true
  min_tls_version                 = "TLS1_2"
  allow_nested_items_to_be_public = false

  # Tags support ownership, environment filtering, and cost governance.
  tags = {
    environment = "dev"
    project     = "marketing-intelligence"
    managed_by  = "terraform"
  }
}

# ADLS Gen2 filesystem (container) where the lake folders and data will live.
# Application paths such as bronze/, silver/, gold/, and checkpoints/ are
# created by the data workloads; this resource creates only the filesystem.
resource "azurerm_storage_data_lake_gen2_filesystem" "datalake" {
  name               = "datalake"
  storage_account_id = azurerm_storage_account.datalake.id
}
