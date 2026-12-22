variable "enable_databricks_access" {
  description = "Look up the shared Databricks workspace and grant its Access Connector access to the lake. Set to false when the workspace does not exist."
  type        = bool
  default     = true
}