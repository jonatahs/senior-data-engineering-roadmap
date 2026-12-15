resource "azurerm_resource_group" "main" {
  name     = "rg-marketing-dev"
  location = "East US 2"

  tags = {
    environment = "dev"
    project     = "marketing-intelligence"
    managed_by  = "terraform"
  }
}
