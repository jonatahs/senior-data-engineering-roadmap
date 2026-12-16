# Cloud Data Engineering Portfolio

Portfólio prático de Engenharia de Dados com projetos de Lakehouse em Microsoft Azure e AWS, usando um cenário fictício de e-commerce.

## Projetos

| Projeto | Escopo | Status |
|---|---|---|
| [Azure E-commerce Lakehouse](projects/azure-ecommerce-lakehouse/README.md) | ADLS Gen2, Azure Data Factory, Event Hubs, Databricks, Delta Lake e Terraform | **DEV: infraestrutura e primeiro fluxo streaming validados** |
| [AWS E-commerce Lakehouse](projects/aws-ecommerce-lakehouse/README.md) | S3, Kinesis, Databricks, Delta Lake e Terraform | Planejado |

## Azure — estado atual

O ambiente DEV possui infraestrutura provisionada por Terraform e um primeiro fluxo de streaming validado:

`Databricks Producer → Azure Event Hubs → Databricks Structured Streaming Consumer → ADLS Gen2 / Delta Bronze`

Os notebooks estão em [databricks/notebooks](projects/azure-ecommerce-lakehouse/databricks/notebooks/). A documentação e o índice de evidências estão no diretório do [projeto Azure](projects/azure-ecommerce-lakehouse/README.md).

## Organização

- `projects/`: implementações específicas por cloud.
- `shared/`: gerador de dados, contratos e recursos reutilizáveis.
- `docs/`: padrões e decisões de engenharia transversais.
- `terraform-az-dev/`: configuração Terraform do ambiente Azure DEV.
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
