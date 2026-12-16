# Resource Group: logical boundary for the resources managed by this DEV stack.
# Keeping the learning environment in its own group makes cost tracking and
# teardown easier without affecting the separately managed Databricks workspace.
resource "azurerm_resource_group" "main" {
  name     = "rg-marketing-dev"
  location = "East US 2"

  # Tags make resources easier to identify, filter, and report on in Azure.
  tags = {
    environment = "dev"
    project     = "marketing-intelligence"
    managed_by  = "terraform"
  }
}
