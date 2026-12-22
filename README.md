# Data Engineering Portfolio: E-commerce Lakehouse

Plataforma de dados para um e-commerce fictício: ingestão **batch** e **streaming** até um Lakehouse em Delta Lake, com infraestrutura em **Terraform** para três ambientes. A primeira implementação é em **Azure**. A mesma solução será refeita em **AWS** para comparar as duas nuvens.

**Tecnologias em uso:** Azure Data Factory · Event Hubs (Kafka) · Databricks · Spark Structured Streaming · Delta Lake · ADLS Gen2 · Terraform · Python · GitHub Actions (testes dos dados)

## Arquitetura

```mermaid
flowchart LR
    CSV["CSV sintéticos"] --> ADF["Azure Data Factory"]
    P["Producer<br/>Databricks"] --> EH["Event Hubs<br/>(Kafka)"]
    EH --> SS["Spark Structured<br/>Streaming"]
    ADF --> B[("Bronze<br/>ADLS Gen2")]
    SS --> B
    B -.-> S[("Silver")]
    S -.-> G[("Gold")]
```

Linha cheia: implementado. Linha tracejada: próximo passo.

## Por onde começar

| Quero ver | Onde |
|---|---|
| A visão geral, com prints da execução | [Projeto Azure](projects/azure-ecommerce-lakehouse/README.md) |
| O código de streaming em Spark | [Notebooks Databricks](projects/azure-ecommerce-lakehouse/databricks/README.md) |
| A infraestrutura como código | [Terraform: módulos e ambientes DEV, HML e PRD](projects/azure-ecommerce-lakehouse/terraform/README.md) |
| As provas de que funcionou | [Índice de evidências](projects/azure-ecommerce-lakehouse/evidence/README.md) |
| Os diagramas detalhados | [Arquitetura batch e streaming](projects/azure-ecommerce-lakehouse/architecture/README.md) |
| O porquê das escolhas | [Decisões de arquitetura (ADRs)](docs/architecture-decisions/README.md) |
| Os dados e sua validação | [Gerador](shared/data-generator/README.md) e [contratos de dados](shared/data-contracts/README.md) |

## O que está pronto

| Etapa | Status |
|---|---|
| Streaming: Event Hubs → Spark → Delta Bronze | ✅ Validado de ponta a ponta em DEV |
| Batch: Azure Data Factory → ADLS Gen2 | ✅ Implementado em DEV |
| Terraform com módulos, state remoto e três ambientes | ✅ DEV, HML e PRD provisionados e depois destruídos para controlar custos |
| Gerador de dados, contratos e testes automáticos | ✅ Rodando no GitHub Actions |
| Camadas Silver e Gold | 🔜 Próximo passo |
| CI/CD do Terraform | 📝 [Desenhado](projects/azure-ecommerce-lakehouse/terraform/README.md#planned-cicd-with-github-actions), não implementado |
| Projeto AWS | 📝 [Planejado](projects/aws-ecommerce-lakehouse/README.md) |

**Resultado do streaming:** eventos consultados com SQL na tabela Bronze.

![Consulta SQL na tabela Bronze](projects/azure-ecommerce-lakehouse/evidence/streaming/07-bronze-sql-query.jpeg)

## Organização do repositório

```text
├── projects/
│   ├── azure-ecommerce-lakehouse/   # arquitetura, notebooks, Terraform e evidências
│   └── aws-ecommerce-lakehouse/     # plano da versão AWS
├── shared/                          # gerador de dados e contratos usados pelas duas nuvens
└── docs/                            # decisões de arquitetura
```

## Segurança e custos

- Nenhum segredo, token ou state do Terraform no Git. Todos os dados são sintéticos.
- Os recursos são criados para as sessões de estudo e destruídos depois.

## Autor

**Jonathan Sales**
