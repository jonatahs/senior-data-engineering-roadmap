# Arquitetura — Azure E-commerce Lakehouse

## Fluxo streaming

```text
Databricks Producer
       | Kafka protocol / SASL_SSL
       v
Azure Event Hubs
       | Kafka source
       v
Databricks Spark Structured Streaming
       | Delta Lake
       v
ADLS Gen2 — Bronze
  - arquivos Parquet
  - _delta_log
  - checkpoint de streaming
```

## Componentes

| Componente | Responsabilidade |
|---|---|
| Azure Event Hubs | Buffer e retenção temporária de eventos |
| Databricks Producer | Geração e publicação de eventos sintéticos |
| Databricks Consumer | Consumo contínuo com Spark Structured Streaming |
| ADLS Gen2 | Armazenamento persistente |
| Delta Lake | Formato transacional sobre arquivos Parquet |
| Terraform | Provisionamento dos recursos Azure |

## Segurança e limites

O acesso ao armazenamento usa o Access Connector existente e RBAC. As credenciais SAS do Event Hubs são armazenadas no Databricks Secret Scope e recuperadas em runtime.

Esta é uma implementação de estudo DEV. Alta disponibilidade, monitoramento operacional, schema evolution e estratégia formal de replay ainda precisam ser avaliados antes de qualquer promoção para HML/PRD.

Detalhes do comportamento de offsets e checkpoints em [streaming-flow.md](streaming-flow.md).
