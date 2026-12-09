# Reusable Terraform Modules

Modules will be extracted after the first root configurations are validated. Keep modules narrowly scoped, pass resource names and tags as inputs, expose only useful outputs, and avoid embedding environment-specific values.

Initial resources are currently defined in the bootstrap and DEV roots. Do not create a module solely to wrap a single resource before a second use case exists.
