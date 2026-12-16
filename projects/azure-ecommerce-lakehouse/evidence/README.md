# Índice de evidências

As capturas devem comprovar funcionalidades implementadas e estar sanitizadas antes de serem adicionadas ao repositório. Remover subscription IDs, tenant IDs, e-mails, tokens, connection strings, SAS keys e dados pessoais.

## Evidências legadas

As capturas existentes em `azure-dev/` representam a fundação inicial do ambiente. Revisar as legendas para refletir o estado atual, sem apagar o histórico.

## Capturas recomendadas

| Categoria | Captura | O que comprova |
|---|---|---|
| Infraestrutura | Inventário Azure DEV | Recursos provisionados |
| ADLS | Filesystem privado | Storage preparado |
| Event Hubs | Namespace e Event Hub | Mensageria provisionada |
| Event Hubs | Políticas SAS com nomes/permissões, sem chaves | Producer Send / Consumer Listen |
| Databricks | Cluster e Secret Scope (sem valores) | Ambiente e gestão de segredos |
| Streaming | Resultado de publicação do Producer | Publicação confirmada |
| Streaming | Progresso do Consumer | Eventos recebidos pelo Spark |
| Data Lake | Arquivos Parquet e `_delta_log` | Persistência Delta |
| Data Lake | SELECT dos registros Bronze | Dados consultáveis |

## Padrão de nomes

- `01-azure-resource-inventory.png`
- `02-eventhub-namespace.png`
- `03-databricks-producer-success.png`
- `04-streaming-consumer-progress.png`
- `05-bronze-delta-files.png`
- `06-bronze-sql-query.png`

Cada imagem deve ter legenda e contexto. Não criar evidências ilustrativas que possam ser confundidas com capturas reais.
