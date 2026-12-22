# Cloud Data Engineering Portfolio

Portfólio prático de Engenharia de Dados com projetos de Lakehouse em Microsoft Azure e AWS, usando um cenário fictício de e-commerce.

## Projetos

| Projeto | Escopo | Status |
|---|---|---|
| [Azure E-commerce Lakehouse](projects/azure-ecommerce-lakehouse/README.md) | ADLS Gen2, Azure Data Factory, Event Hubs, Databricks, Delta Lake e Terraform | **DEV: pipelines batch e streaming implementados** |
| [AWS E-commerce Lakehouse](projects/aws-ecommerce-lakehouse/README.md) | S3, Kinesis, Databricks, Delta Lake e Terraform | Planejado |

## Azure — pipelines implementados

### Streaming: Event Hubs → Structured Streaming → Delta Bronze

![Arquitetura streaming Azure](projects/azure-ecommerce-lakehouse/architecture/diagrams/streaming-architecture.svg)

Eventos de pedidos publicados por um producer Databricks no Event Hubs (endpoint Kafka), consumidos com Spark Structured Streaming e gravados em Delta no ADLS Gen2. Validado ponta a ponta, até a consulta SQL na Bronze:

![Consulta SQL na tabela Bronze](projects/azure-ecommerce-lakehouse/evidence/streaming/07-bronze-sql-query.jpeg)

### Batch: Azure Data Factory → ADLS Gen2

![Arquitetura batch Azure](projects/azure-ecommerce-lakehouse/architecture/diagrams/batch-architecture.svg)

Todas as evidências (Secret Scope, métricas do Event Hubs, producer, consumer, arquivos Delta, ADF e inventário) estão no [README do projeto Azure](projects/azure-ecommerce-lakehouse/README.md) e no [índice de evidências](projects/azure-ecommerce-lakehouse/evidence/README.md).

## Organização

- `projects/`: implementações específicas por cloud.
- `shared/`: gerador de dados, contratos e recursos reutilizáveis.
- `docs/`: padrões e decisões de engenharia transversais.
- `terraform-az/`: Terraform Azure com módulos e ambientes DEV, HML e PRD ([fluxo de promoção](terraform-az/README.md)).
- `terraform-az-bootstrap/`: state remoto do Terraform.
- `terraform-az-dev/`: configuração legada do DEV, substituída por `terraform-az/envs/dev`.
- `.github/workflows/`: automações de validação.

## Princípios

- Infraestrutura reproduzível e mudanças revisadas por pull request.
- Nenhum segredo, token, chave ou dado pessoal real no Git.
- Dados sintéticos para demonstração.
- Controle explícito de custos e ciclo de vida dos recursos.
- Evidências vinculadas a funcionalidades realmente implementadas.
- HML/PRD somente após validação do processo em DEV.

## Segurança e custos

Serviços Azure, Databricks, Event Hubs, armazenamento e monitoramento podem gerar custos. Provisionar somente durante as sessões de estudo e destruir recursos de consumo quando não estiverem em uso. Terraform state e arquivos de variáveis locais não devem ser versionados.

## Autor

**Jonathan Sales** — Data Engineering Portfolio.
