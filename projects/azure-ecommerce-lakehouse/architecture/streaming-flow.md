# Fluxo de streaming

![Arquitetura streaming](diagrams/streaming-architecture.svg)

## Producer

O notebook `02_eventhub_producer.ipynb` gera eventos sintéticos de ciclo de vida de pedidos, serializa os eventos em JSON e publica no Event Hub `ecommerce-events` pelo endpoint Kafka.

## Event Hubs

O Event Hubs recebe e retém eventos temporariamente conforme a política configurada. Os consumidores leem por partição e controlam offsets; não é uma fila FIFO tradicional.

## Consumer

O notebook `01_eventhub_streaming_ingestion.ipynb` consome o tópico Kafka correspondente ao Event Hub e grava os registros em Delta Bronze no ADLS Gen2.

- Saída: Delta (arquivos Parquet e diretório `_delta_log`).
- Modo: append.
- Checkpoint: ADLS Gen2 em `checkpoints/ecommerce/events-v2`.
- Starting offsets: `latest`.

## Decisões atuais

| Tema | Decisão em DEV |
|---|---|
| Esquema | JSON com `event_id`, `event_type`, `event_version`, `order_id`, `event_time`, `producer`, `payload` |
| Chave Kafka | `event_id` |
| Partições | 2 |
| Checkpoint | `checkpoints/ecommerce/events-v2` no ADLS |
| Offsets iniciais | `latest` |
| Trigger | micro-batch de 10 s, append |

## Retomada e replay

Com checkpoint válido, Structured Streaming recupera o progresso a partir dos offsets persistidos. Sem checkpoint válido, `startingOffsets=latest` inicia nos offsets mais recentes no momento da inicialização; não faz replay de todo o histórico retido. O Event Hubs mantém eventos apenas durante o período de retenção configurado.

## Validação

| Etapa | Evidência |
|---|---|
| Segredos no Secret Scope | [01-databricks-secret-scope](../evidence/streaming/01-databricks-secret-scope.jpeg) |
| Mensagens chegando no Event Hubs | [02-eventhubs-namespace-metrics](../evidence/streaming/02-eventhubs-namespace-metrics.jpeg) |
| Producer publicando | [03-producer-publishing-batches](../evidence/streaming/03-producer-publishing-batches.jpeg) |
| Consumer ativo | [04-consumer-streaming-to-bronze](../evidence/streaming/04-consumer-streaming-to-bronze.jpeg) |
| Parquet no ADLS | [05-bronze-delta-parquet-files](../evidence/streaming/05-bronze-delta-parquet-files.jpeg) |
| `_delta_log` | [06-bronze-delta-log](../evidence/streaming/06-bronze-delta-log.jpeg) |
| Bronze consultável | [07-bronze-sql-query](../evidence/streaming/07-bronze-sql-query.jpeg) |

## Pendências

Event time vs. ingestion time, eventos atrasados, deduplicação por `event_id`, replay, mensagens inválidas e latência ponta a ponta.
