# Índice de evidências

Capturas reais das execuções em Azure. Antes de entrar no repositório, cada imagem é revisada para remover subscription IDs, tenant IDs, e-mails, tokens, connection strings, SAS keys e dados pessoais.

## Streaming — `streaming/`

| # | Arquivo | O que comprova |
|---|---|---|
| 01 | [01-databricks-secret-scope.jpeg](streaming/01-databricks-secret-scope.jpeg) | Chaves do producer e do consumer cadastradas no scope `ecommerce-streaming` (sem valores) |
| 02 | [02-eventhubs-namespace-metrics.jpeg](streaming/02-eventhubs-namespace-metrics.jpeg) | Namespace Standard, Kafka habilitado, tags Terraform e tráfego recebido. ID da assinatura ocultado |
| 03 | [03-producer-publishing-batches.jpeg](streaming/03-producer-publishing-batches.jpeg) | Producer publicando lotes com sucesso |
| 04 | [04-consumer-streaming-to-bronze.jpeg](streaming/04-consumer-streaming-to-bronze.jpeg) | Query Structured Streaming ativa gravando Delta |
| 05 | [05-bronze-delta-parquet-files.jpeg](streaming/05-bronze-delta-parquet-files.jpeg) | Arquivos Parquet em `bronze/ecommerce/events`. Conta de usuário ocultada |
| 06 | [06-bronze-delta-log.jpeg](streaming/06-bronze-delta-log.jpeg) | Commits no `_delta_log` |
| 07 | [07-bronze-sql-query.jpeg](streaming/07-bronze-sql-query.jpeg) | `SELECT` retornando os eventos da Bronze |

As capturas são anteriores aos módulos Terraform e mostram o namespace `ehns-marketing-dev-js2026`. O Terraform atual cria `evhns-marketing-dev-std`.

## Batch — `batch/`

| # | Arquivo | O que comprova |
|---|---|---|
| 01 | [01-adls-filesystem-datalake.webp](batch/01-adls-filesystem-datalake.webp) | Filesystem privado `datalake` no ADLS Gen2 |
| 02 | [02-data-factory-studio.webp](batch/02-data-factory-studio.webp) | Workspace do Azure Data Factory |
| 03 | [03-azure-resource-inventory.webp](batch/03-azure-resource-inventory.webp) | Recursos DEV provisionados em East US 2 |

## Ambientes — `environments/`

Infraestrutura criada pelos módulos de [terraform/](../terraform/README.md). DEV, HML e PRD foram provisionados com os mesmos módulos em 22/12/2026, cada um com seu resource group e seu state. As capturas registram esse provisionamento; os ambientes não ficam ligados de forma permanente, para controlar custos.

| # | Arquivo | O que comprova |
|---|---|---|
| 01 | [01-dev-resource-group.webp](environments/01-dev-resource-group.webp) | Resource group `rg-marketing-dev` em East US 2 com Data Factory, Event Hubs e Storage Account, e a tag `managed_by: terraform`. ID da assinatura, conta e diretório ocultados |
| 02 | [02-hml-resource-group.webp](environments/02-hml-resource-group.webp) | Resource group `rg-marketing-hml` em East US 2 com os mesmos três serviços do DEV e a tag `environment: hml`. ID da assinatura, conta e diretório ocultados |
| 03 | [03-prd-resource-group.webp](environments/03-prd-resource-group.webp) | Resource group `rg-marketing-prd` em East US 2 com os mesmos três serviços e a tag `environment: prd`. ID da assinatura, conta e diretório ocultados |

## Capturas que ainda valem a pena

- Batch: execução concluída do pipeline no Monitor do ADF e pastas por entidade no ADLS.
- Event Hubs: políticas SAS com nomes e permissões, sem chaves.

## Padrão

- Pasta por pipeline (`batch/`, `streaming/`) ou por tema (`environments/`), prefixo numérico na ordem do fluxo, nome em inglês e kebab-case.
- Toda imagem precisa de legenda no README do projeto.
- Não criar evidências ilustrativas que possam ser confundidas com capturas reais. Diagramas ficam em `architecture/diagrams/`.
