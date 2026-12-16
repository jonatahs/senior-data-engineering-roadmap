# Azure E-commerce Lakehouse

**Cloud:** Microsoft Azure | **Região DEV:** East US 2  
**Workloads:** fundação batch e primeiro fluxo streaming validado  
**IaC:** Terraform / AzureRM  
**Processamento:** Databricks, Apache Spark Structured Streaming e Delta Lake

## Objetivo

Construir uma plataforma analítica para um cenário fictício de e-commerce, demonstrando ingestão, armazenamento, processamento e evolução para um Lakehouse com camadas Bronze, Silver e Gold.

## Arquitetura implementada — streaming

`Databricks Producer → Azure Event Hubs → Databricks Consumer → ADLS Gen2 / Delta Bronze`

- **Producer:** notebook Databricks que gera eventos sintéticos e publica pelo protocolo Kafka.
- **Mensageria:** Event Hubs namespace `ehns-marketing-dev-js2026`, Event Hub `ecommerce-events`.
- **Consumer:** Spark Structured Streaming, com autenticação SASL/PLAIN recuperada do Databricks Secret Scope.
- **Persistência:** ADLS Gen2, filesystem `datalake`, caminho `bronze/ecommerce/events`, formato Delta (Parquet + `_delta_log`).
- **Checkpoint:** caminho dedicado no ADLS Gen2.

## Infraestrutura

O Terraform em [terraform-az-dev](../../terraform-az-dev/) administra a infraestrutura DEV: Resource Group, Storage Account/ADLS Gen2, Data Factory, Event Hubs, Event Hub, políticas SAS e atribuições RBAC. O workspace Databricks existente e seu Access Connector são consultados como recursos existentes, não criados por essa configuração.

Não publique connection strings, SAS keys, tokens, state files ou outros dados sensíveis.

## Código Databricks

- [01 — Event Hubs streaming ingestion (Consumer)](databricks/notebooks/01_eventhub_streaming_ingestion.ipynb)
- [02 — Event Hubs Producer](databricks/notebooks/02_eventhub_producer.ipynb)
- [Notas dos notebooks](databricks/README.md)

## Documentação

- [Arquitetura](architecture/README.md)
- [Fluxo streaming](architecture/streaming-flow.md)
- [Provisionamento e ciclo de vida](terraform/README.md)
- [Índice de evidências](evidence/README.md)

## Status

| Capacidade | Status |
|---|---|
| Infraestrutura DEV com Terraform | Implementada |
| Integração Databricks com ADLS Gen2 | Validada |
| Event Hubs e políticas SAS | Provisionados |
| Producer → Event Hubs | Teste de publicação validado |
| Consumer → Delta Bronze | Fluxo inicial executado; evidência visual pendente |
| Consulta SQL da Bronze | Registrar evidência |
| Batch ingestion end-to-end | Próxima etapa |
| CI/CD para Terraform e notebooks | Planejado |
| HML e PRD | Não provisionados |

## Segurança e custos

Secrets são mantidos no Databricks Secret Scope; seus valores nunca devem ser incluídos nos notebooks exportados ou no Git. Revisar outputs e metadados antes de publicar notebooks. Event Hubs e clusters Databricks podem gerar custos enquanto ativos. Consulte o [runbook de infraestrutura](terraform/README.md) antes de iniciar ou destruir recursos.
