# Fluxo batch

Os CSVs ficam neste repositório público no GitHub. O Azure Data Factory lê os arquivos por HTTP e copia os dados para o data lake.

![Arquitetura batch](diagrams/batch-architecture.svg)

## O caminho do arquivo, passo a passo

| # | Etapa | Onde acontece |
|---|---|---|
| 1 | O gerador em Python cria os CSVs sintéticos | [`shared/data-generator`](../../../shared/data-generator/README.md) |
| 2 | Os CSVs são versionados no Git | [`shared/data-generator/sample-data/batch/`](../../../shared/data-generator/sample-data/batch/) |
| 3 | O linked service HTTP conecta o ADF ao GitHub | ADF `adf-marketing-dev-std` |
| 4 | O dataset de origem aponta para o CSV | ADF |
| 5 | A Copy activity copia os dados da origem para o destino | ADF |
| 6 | O dataset de destino grava no data lake | ADLS Gen2 `stmarketingdevsalestdy`, filesystem `datalake` |

## Arquivos de origem

| Arquivo | Registros |
|---|---:|
| `customers.csv` | 80 |
| `products.csv` | 40 |
| `orders.csv` | 200 |
| `order_items.csv` | 300 |
| `payments.csv` | 200 |
| `shipments.csv` | 150 |
| **Total** | **970** |

O GitHub Actions valida esses arquivos com o [contrato de dados v1](../../../shared/data-contracts/README.md).

**Vantagem de ler do GitHub:** os dados são sintéticos e públicos, então não é preciso manter um banco ou servidor de origem ligado. Qualquer pessoa pode abrir os mesmos arquivos que o pipeline lê.

## O que o Terraform cria

O [módulo data_factory](../terraform/modules/data_factory/main.tf) cria a factory e dá à sua Managed Identity a função `Storage Blob Data Contributor`, só na Storage Account do projeto. O pipeline, os datasets e os linked services foram criados e executados no ADF Studio, fora do Terraform. A definição deles não está neste repositório.

## Próximos passos

- Transformação Bronze → Silver no Databricks.
