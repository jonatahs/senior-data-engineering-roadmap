# Ingestão streaming — Azure

**Implementado em DEV:** Producer Databricks → Event Hubs (endpoint Kafka) → Spark Structured Streaming → Delta Bronze no ADLS Gen2. É consumo direto do stream de eventos, não entrega de arquivos quase em tempo real.

- Arquitetura e fluxo: [streaming-flow.md](../../architecture/streaming-flow.md)
- Código: [notebooks Databricks](../../databricks/README.md)
- Evidências: [evidence/streaming](../../evidence/README.md#streaming--streaming)

## Decisões atuais

| Tema | Decisão em DEV |
|---|---|
| Esquema | JSON com `event_id`, `event_type`, `event_version`, `order_id`, `event_time`, `producer`, `payload` |
| Chave Kafka | `event_id` |
| Partições | 2 |
| Checkpoint | `checkpoints/ecommerce/events-v2` no ADLS |
| Offsets iniciais | `latest` |
| Trigger | micro-batch de 10 s, append |

## Próximos itens a documentar

Event time vs. ingestion time, eventos atrasados, deduplicação por `event_id`, replay, mensagens inválidas e latência ponta a ponta.
