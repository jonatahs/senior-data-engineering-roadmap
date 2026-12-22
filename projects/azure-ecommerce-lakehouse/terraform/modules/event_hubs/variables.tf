variable "namespace_name" {
  description = "Globally unique Event Hubs namespace name."
  type        = string
}
variable "resource_group_name" {
  description = "Resource group where the namespace is created."
  type        = string
}
variable "location" {
  description = "Azure region."
  type        = string
}
variable "eventhub_name" {
  description = "Event Hub (topic) that receives e-commerce events."
  type        = string
  default     = "ecommerce-events"
}
variable "capacity" {
  description = "Throughput units of the Standard namespace."
  type        = number
  default     = 1
}
variable "partition_count" {
  description = "Event Hub partitions (parallelism). Cannot be reduced after creation."
  type        = number
  default     = 2
}
variable "message_retention" {
  description = "Message retention in days."
  type        = number
  default     = 1
}
variable "tags" {
  description = "Tags applied to the namespace."
  type        = map(string)
  default     = {}
}