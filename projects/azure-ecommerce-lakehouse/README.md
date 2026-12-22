# Azure E-commerce Lakehouse

**Cloud:** Microsoft Azure | **Região DEV:** East US 2 | **IaC:** Terraform / AzureRM  
**Workloads:** ingestão **batch** (Azure Data Factory) e **streaming** (Event Hubs + Spark Structured Streaming)  
**Armazenamento:** ADLS Gen2 + Delta Lake

Plataforma analítica para um cenário fictício de e-commerce, com dois caminhos de ingestão independentes que gravam na camada Bronze do Lakehouse e evoluirão para Silver e Gold ([ADR-0002](../../docs/architecture-decisions/ADR-0002-azure-lakehouse-and-ingestion.md)).

| Pipeline | Fluxo | Status |
|---|---|---|
| [Batch](#pipeline-batch) | CSV sintéticos → Azure Data Factory → ADLS Gen2 | Implementado em DEV |
| [Streaming](#pipeline-streaming) | Producer Databricks → Event Hubs → Structured Streaming → Delta Bronze | Implementado e validado ponta a ponta em DEV |

---

## Pipeline streaming

![Arquitetura streaming](architecture/diagrams/streaming-architecture.svg)

1. **Producer** — o notebook [02_eventhub_producer](databricks/notebooks/02_eventhub_producer.ipynb) gera eventos de ciclo de vida de pedidos (`order.created`, `payment.captured`, `order.shipped`, `order.delivered`, `order.cancelled`) e publica em lotes no Event Hub pelo endpoint Kafka (porta 9093, SASL_SSL).
2. **Event Hubs** — namespace `evhns-marketing-dev-std`, hub `ecommerce-events` com 2 partições e retenção de 1 dia. Política SAS `producer-policy` só envia; `consumer-policy` só lê.
3. **Consumer** — o notebook [01_eventhub_streaming_ingestion](databricks/notebooks/01_eventhub_streaming_ingestion.ipynb) lê o tópico com Spark Structured Streaming (trigger de 10 s) e grava em modo append.
4. **Bronze** — tabela Delta em `abfss://datalake@stmarketingdevsalestdy.dfs.core.windows.net/bronze/ecommerce/events`, com checkpoint em `checkpoints/ecommerce/events-v2`.

As connection strings ficam no Databricks Secret Scope `ecommerce-streaming` e são lidas em runtime com `dbutils.secrets.get`. Detalhes de offsets, checkpoint e replay em [streaming-flow.md](architecture/streaming-flow.md).

### Evidências da execução

**1. Segredos cadastrados no Secret Scope** (somente os nomes das chaves, sem valores)

![Secret Scope com as chaves do producer e do consumer](evidence/streaming/01-databricks-secret-scope.jpeg)

**2. Event Hubs recebendo mensagens** — namespace Standard com superfície Kafka habilitada e picos de requests, mensagens e throughput durante os testes

As capturas de streaming são anteriores aos módulos Terraform, quando o namespace se chamava `ehns-marketing-dev-js2026`. O nome atual é `evhns-marketing-dev-std`.

![Métricas do namespace Event Hubs](evidence/streaming/02-eventhubs-namespace-metrics.jpeg)

**3. Producer publicando lotes de eventos**

![Producer publicando lotes no Event Hubs](evidence/streaming/03-producer-publishing-batches.jpeg)

**4. Consumer ativo gravando na Bronze** (query de streaming com dashboard de progresso)

![Consumer Structured Streaming gravando em Delta](evidence/streaming/04-consumer-streaming-to-bronze.jpeg)

**5. Arquivos Parquet da tabela Delta no ADLS Gen2**

![Arquivos Parquet em bronze/ecommerce/events](evidence/streaming/05-bronze-delta-parquet-files.jpeg)

**6. Transaction log do Delta (`_delta_log`)** — um commit por micro-batch gravado

![Diretório _delta_log com commits](evidence/streaming/06-bronze-delta-log.jpeg)

**7. Consulta SQL na Bronze** — eventos consultáveis com chave, payload JSON e tópico de origem

![SELECT na tabela Bronze](evidence/streaming/07-bronze-sql-query.jpeg)

---

## Pipeline batch

![Arquitetura batch](architecture/diagrams/batch-architecture.svg)

1. **Fonte** — arquivos CSV sintéticos do [data-generator](../../shared/data-generator/README.md) (`customers`, `products`, `orders`, `order_items`, `payments`, `shipments`).
2. **Orquestração** — Azure Data Factory `adf-marketing-dev-std` executa o pipeline de cópia.
3. **Destino** — ADLS Gen2 `stmarketingdevsalestdy`, filesystem `datalake`, uma pasta por entidade de origem.
4. **Acesso** — a Managed Identity do ADF tem `Storage Blob Data Contributor` na Storage Account. Nenhuma chave fica no pipeline.

Detalhes em [batch-flow.md](architecture/batch-flow.md).

### Evidências da execução

**1. ADLS Gen2 — filesystem `datalake`**

![Filesystem privado do ADLS Gen2](evidence/batch/01-adls-filesystem-datalake.webp)

**2. Azure Data Factory Studio**

![Workspace do Azure Data Factory](evidence/batch/02-data-factory-studio.webp)

**3. Inventário dos recursos Azure DEV**

![Inventário dos recursos Azure em East US 2](evidence/batch/03-azure-resource-inventory.webp)

---

## Infraestrutura

O Terraform em [terraform/](terraform/README.md) provisiona Resource Group, Storage Account/ADLS Gen2, Data Factory, namespace e hub do Event Hubs, políticas SAS e atribuições RBAC. O workspace Databricks e seu Access Connector já existiam e são lidos como data sources.

O código fica em módulos reutilizáveis, com um diretório por ambiente. DEV, HML e PRD foram provisionados com os mesmos módulos em 22/12/2026, cada um com seu resource group e seu state. As capturas registram esse provisionamento; os ambientes não ficam ligados de forma permanente, para controlar custos.

**Resource group DEV criado pelo Terraform**

![Resource group rg-marketing-dev com Data Factory, Event Hubs e Storage Account](evidence/environments/01-dev-resource-group.webp)

**Resource group HML criado pelos mesmos módulos**

![Resource group rg-marketing-hml com Data Factory, Event Hubs e Storage Account](evidence/environments/02-hml-resource-group.webp)

**Resource group PRD criado pelos mesmos módulos**

![Resource group rg-marketing-prd com Data Factory, Event Hubs e Storage Account](evidence/environments/03-prd-resource-group.webp)

## Estrutura do projeto

```text
azure-ecommerce-lakehouse/
├── architecture/            # fluxos batch e streaming, diagramas SVG
├── data-model/              # modelo de dados e métricas de negócio
├── data-quality/            # regras de qualidade para Silver e Gold
├── databricks/notebooks/    # producer e consumer de streaming
├── evidence/                # capturas de batch, streaming e ambientes
└── terraform/
    ├── bootstrap/           # storage do state remoto
    ├── modules/             # storage, data_factory, event_hubs, databricks_access
    └── envs/{dev,hml,prd}/  # um state por ambiente
```

## Status

| Capacidade | Status |
|---|---|
| Infraestrutura DEV com Terraform | Implementada; recursos destruídos entre sessões para controlar custos |
| Ingestão batch com Azure Data Factory | Implementada em DEV |
| Producer → Event Hubs | Validado |
| Consumer → Delta Bronze | Validado |
| Consulta SQL da Bronze | Validada |
| Export do pipeline ADF (JSON) para o repositório | Pendente |
| Silver e Gold | Próximo passo |
| CI/CD para Terraform e notebooks | Planejado ([desenho](terraform/README.md#planned-cicd-with-github-actions)); a promoção hoje é manual |
| Infraestrutura HML e PRD com Terraform | Provisionamento validado em 22/12/2026; ambientes não permanentes |

## Segurança e custos

- Segredos só no Databricks Secret Scope. Nenhuma connection string, SAS key, token ou state file no Git.
- Capturas revisadas antes do commit: ID da assinatura e conta de usuário foram ocultados.
- Event Hubs Standard cobra por hora mesmo sem tráfego, e clusters Databricks cobram enquanto ligados. Destrua os recursos ao fim de cada sessão (veja o [runbook](terraform/README.md)).

## Documentação

- [Arquitetura](architecture/README.md) · [Fluxo batch](architecture/batch-flow.md) · [Fluxo streaming](architecture/streaming-flow.md)
- [Terraform: módulos, ambientes e promoção](terraform/README.md)
- [Modelo de dados](data-model/README.md) · [Métricas de negócio](data-model/business-metrics.md) · [Regras de qualidade](data-quality/README.md)
- [Notebooks Databricks](databricks/README.md)
- [Índice de evidências](evidence/README.md)
