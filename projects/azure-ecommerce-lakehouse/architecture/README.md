# Arquitetura — Azure E-commerce Lakehouse

O projeto separa batch e streaming em caminhos de ingestão independentes ([ADR-0002](../../../docs/architecture-decisions/ADR-0002-azure-lakehouse-and-ingestion.md)). Os dois gravam no mesmo data lake (`stmarketingdevsalestdy` / `datalake`), em pastas Bronze separadas por origem, e convergem depois nas camadas Silver e Gold.

## Visão geral

```mermaid
flowchart LR
    subgraph Batch
        CSV[CSV sintéticos] --> ADF[Azure Data Factory]
    end
    subgraph Streaming
        P[Producer Databricks] -->|Kafka 9093| EH[Event Hubs<br/>ecommerce-events]
        EH --> C[Consumer<br/>Structured Streaming]
    end
    ADF --> BZ[(ADLS Gen2<br/>Bronze)]
    C -->|Delta append| BZ
    BZ -.-> SV[(Silver)] -.-> GD[(Gold)]
```

## Streaming

![Arquitetura streaming](diagrams/streaming-architecture.svg)

Fluxo detalhado: [streaming-flow.md](streaming-flow.md).

## Batch

![Arquitetura batch](diagrams/batch-architecture.svg)

Fluxo detalhado: [batch-flow.md](batch-flow.md).

## Componentes

| Componente | Recurso DEV | Responsabilidade |
|---|---|---|
| Azure Data Factory | `adf-marketing-dev-std` | Orquestrar a cópia dos arquivos batch |
| Azure Event Hubs | `evhns-marketing-dev-std` / `ecommerce-events` | Receber e reter eventos (2 partições, 1 dia) |
| Databricks Producer | notebook `02_eventhub_producer` | Gerar e publicar eventos sintéticos |
| Databricks Consumer | notebook `01_eventhub_streaming_ingestion` | Consumir com Structured Streaming e gravar Delta |
| Databricks Secret Scope | `ecommerce-streaming` | Guardar as connection strings SAS |
| ADLS Gen2 | `stmarketingdevsalestdy` / `datalake` | Armazenamento persistente do Lakehouse |
| Delta Lake | `bronze/ecommerce/events` | Tabela transacional sobre Parquet |
| Terraform | [`terraform/`](../terraform/README.md) | Provisionar os recursos Azure |

## Segurança

- **Batch:** Managed Identity do ADF com `Storage Blob Data Contributor`, sem chaves no pipeline.
- **Streaming:** políticas SAS separadas por função (Send para o producer, Listen para o consumer), guardadas no Secret Scope.
- **Databricks → ADLS:** Access Connector existente com RBAC.

## Limites atuais

Implementação de estudo em DEV. Alta disponibilidade, monitoramento operacional, schema evolution, deduplicação e estratégia formal de replay ainda precisam ser avaliados antes de qualquer promoção para HML/PRD.

## Editar os diagramas

Os SVGs em [diagrams/](diagrams/) são texto puro: abra no editor ou no navegador e altere rótulos diretamente.
