# Azure E-commerce Lakehouse

**Cloud:** Microsoft Azure | **Região DEV:** East US 2  
**Workloads:** fundação batch e primeiro fluxo streaming validado  
**IaC:** Terraform / AzureRM  
**Processamento:** Databricks, Apache Spark Structured Streaming e Delta Lake

## Objetivo

Construir uma plataforma analítica para um cenário fictício de e-commerce, demonstrando ingestão, armazenamento, processamento e evolução para um Lakehouse com camadas Bronze, Silver e Gold.

## Evidências da fundação batch — Azure DEV

As imagens abaixo registram a fundação inicial do ambiente batch, antes da implementação do fluxo streaming. São evidências históricas da implantação, não indicam que os recursos continuam ativos.

### ADLS Gen2 — filesystem datalake

O filesystem privado `datalake` foi criado na Storage Account do projeto.

![Filesystem privado do ADLS Gen2](evidence/azure-dev/01-adls-filesystem.webp)

### Azure Data Factory Studio

O workspace do Data Factory estava provisionado e disponível para configuração de pipelines.

![Workspace do Azure Data Factory](evidence/azure-dev/02-data-factory-studio.webp)

### Inventário dos recursos Azure DEV

Captura do inventário dos recursos provisionados na região East US 2.

![Inventário dos recursos Azure DEV](evidence/azure-dev/03-resource-overview.webp)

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
| Infraestrutura DEV com Terraform | Implementada e posteriormente destruída para controle de custos |
| Integração Databricks com ADLS Gen2 | Validada durante a execução do ambiente |
| Event Hubs e políticas SAS | Provisionados durante a execução do ambiente |
| Producer → Event Hubs | Teste de publicação validado |
| Consumer → Delta Bronze | Fluxo inicial executado |
| Consulta SQL da Bronze | Evidência a registrar |
| Batch ingestion end-to-end | Em desenvolvimento |
| CI/CD para Terraform e notebooks | Planejado |
| HML e PRD | Não provisionados |

## Segurança e custos

Secrets são mantidos no Databricks Secret Scope; seus valores nunca devem ser incluídos nos notebooks exportados ou no Git. Revisar outputs e metadados antes de publicar notebooks. Event Hubs e clusters Databricks podem gerar custos enquanto ativos. Consulte o [runbook de infraestrutura](terraform/README.md) antes de iniciar ou destruir recursos.
