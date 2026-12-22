# Fluxo batch

![Arquitetura batch](diagrams/batch-architecture.svg)

## Fonte

Arquivos CSV gerados por [shared/data-generator](../../../shared/data-generator/README.md): `customers`, `products`, `orders`, `order_items`, `payments` e `shipments` (970 registros sintéticos), validados contra o [contrato de dados v1](../../../shared/data-contracts/README.md).

## Orquestração — Azure Data Factory

- Factory: `adf-marketing-dev-std`, provisionada em [modules/data_factory](../terraform/modules/data_factory/main.tf).
- Pipeline com Copy activity lendo os CSVs e gravando no ADLS Gen2.
- Linked Service do ADLS Gen2 autenticado pela Managed Identity da factory.

## Destino — ADLS Gen2

- Storage Account `stmarketingdevsalestdy`, filesystem `datalake`.
- Uma pasta por entidade de origem na zona Bronze, separada da Bronze de streaming.

## Segurança

A Managed Identity (system-assigned) do ADF recebe `Storage Blob Data Contributor` apenas no escopo da Storage Account. Nenhuma chave de acesso fica no pipeline.

## Pendências

- Exportar a definição do pipeline ADF (JSON ou ARM) para o repositório, para que o pipeline fique versionado.
- Registrar captura de uma execução concluída no Monitor do ADF.
- Definir estratégia incremental (watermark), idempotência, retries, reconciliação e reprocessamento.
- Transformação Bronze → Silver no Databricks.
