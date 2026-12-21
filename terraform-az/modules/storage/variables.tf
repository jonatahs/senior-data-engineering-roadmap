variable "storage_account_name" { type = string }  # único no mundo: um por ambiente
variable "resource_group_name"  { type = string }  
variable "location"             { type = string }

variable "replication_type" {
  type    = string
  default = "LRS"   # barato; numa empresa, prd usaria ZRS/GRS
}

variable "filesystem_name" {
  type    = string
  default = "datalake"
}

variable "tags" {
  type    = map(string)
  default = {}      # quem chama decide o environment
}