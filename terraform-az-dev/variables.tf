# Input variable for the Event Hubs namespace.
# Namespace names must be globally unique in Azure, so the value is supplied
# at plan/apply time (or through a private terraform.tfvars file) rather than
# hard-coded into the resource definition.
variable "eventhub_namespace_name" {
  description = "Globally unique name for the Event Hubs namespace."
  type        = string
}
