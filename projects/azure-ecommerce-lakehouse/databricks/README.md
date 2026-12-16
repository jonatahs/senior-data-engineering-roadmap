# Databricks notebooks

Os notebooks implementam o primeiro fluxo de streaming do projeto.

| Notebook | Responsabilidade |
|---|---|
| [01 — Consumer](notebooks/01_eventhub_streaming_ingestion.ipynb) | Consumir eventos do Event Hubs via Kafka e gravar na camada Delta Bronze do ADLS Gen2. |
| [02 — Producer](notebooks/02_eventhub_producer.ipynb) | Gerar eventos sintéticos de e-commerce e publicá-los no Event Hubs. |

## Ordem de execução

1. Iniciar o cluster Databricks compatível.
2. Executar o Consumer e confirmar que a query está ativa.
3. Executar o Producer para publicar eventos.
4. Validar o progresso do Consumer e consultar a camada Bronze.

O Consumer usa `startingOffsets=latest`; sem checkpoint válido, começa pelos offsets mais recentes no momento da inicialização. Um checkpoint válido permite retomar o progresso persistido.

## Segredos

Os notebooks recuperam connection strings usando `dbutils.secrets.get`. Nomes de scopes e chaves podem ser documentados; valores nunca devem ser incluídos no Git, outputs ou documentação.

## Revisão antes de exportar

- Limpar outputs que contenham dados sensíveis ou informações pessoais.
- Não exportar connection strings, SAS keys, tokens ou conteúdo de variáveis secretas.
- Confirmar que caminhos e nomes de recursos correspondem ao ambiente documentado.
