# Fluxo de streaming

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

## Retomada e replay

Com checkpoint válido, Structured Streaming recupera o progresso a partir dos offsets persistidos. Sem checkpoint válido, `startingOffsets=latest` inicia nos offsets mais recentes no momento da inicialização; não faz replay de todo o histórico retido. O Event Hubs mantém eventos apenas durante o período de retenção configurado.

## Validação

Registrar evidências de: (1) Producer publicando, (2) Consumer ativo e com progresso, (3) registros consultáveis na Bronze e (4) arquivos Parquet e `_delta_log` no ADLS. Consulte o [índice de evidências](../evidence/README.md).
