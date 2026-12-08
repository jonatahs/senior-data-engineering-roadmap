# Azure Project Architecture

**Status:** Conceptual target architecture. No cloud resources are claimed as deployed.

## 1. Logical data flow

```mermaid
flowchart TD
    A[Operational extracts / synthetic generator] --> B[ADF batch ingestion]
    C[Order and payment event producers] --> D[Azure Event Hubs]
    B --> E[ADLS Gen2 landing]
    D --> F[Databricks Structured Streaming]
    E --> G[Databricks batch processing]
    F --> H[Delta Bronze]
    G --> H
    H --> I[Delta Silver]
    I --> J[Delta Gold]
    J --> K[Databricks SQL / Power BI]
```

This is a logical view. The exact connector, authentication, and deployment model must be validated against the selected Azure Databricks workspace and edition before implementation.

## 2. Batch path

1. Generate synthetic customers, products, orders, order items, payments, and shipments.
2. Place source extracts in a controlled landing location.
3. Use Azure Data Factory to orchestrate ingestion into ADLS Gen2.
4. Apply a documented initial-load and incremental-load strategy.
5. Process the data with Databricks into Bronze, Silver, and Gold Delta tables.
6. Validate row counts, keys, totals, and business metrics.

The first iteration favors files as the source to avoid a permanently running database. A PostgreSQL or SQL Server source with Self-hosted IR can be added as an advanced extension.

## 3. Streaming path

1. Generate order and payment lifecycle events with unique event IDs.
2. Publish events to Azure Event Hubs.
3. Consume events with Databricks Structured Streaming.
4. Persist raw events and ingestion metadata to Bronze.
5. Deduplicate and validate events in Silver.
6. Update Gold operational/analytical aggregates with explicit event-time and late-arrival semantics.

Event Hubs connector compatibility, authentication, network access, and checkpoint storage must be validated with the actual workspace edition and configuration.

## 4. Medallion design

- **Bronze:** source-aligned, append-oriented data; preserve payloads and ingestion metadata.
- **Silver:** typed, standardized, deduplicated, validated entities and events.
- **Gold:** dimensional facts/dimensions and business aggregates for reporting.

Batch and streaming may land in separate Bronze tables before being conformed into shared Silver entities. Do not combine different grains without an explicit model.

## 5. Platform concerns

- Terraform-managed infrastructure and isolated state per environment.
- DEV first; PRE and PRD configuration prepared but not continuously provisioned.
- Managed identity and least privilege where supported.
- Key Vault for application secrets; no secrets in Git.
- Data quality gates and quarantine paths.
- Checkpoints, idempotency, replay, and recovery.
- Monitoring of ADF runs, Databricks jobs, streaming lag, data quality, storage, and spend.
- GitHub Actions CI/CD with OIDC where supported.

## 6. Implementation phases

1. Business requirements, logical model, and synthetic data contracts.
2. Azure DEV foundation and Terraform state bootstrap.
3. Batch ingestion and Bronze/Silver/Gold.
4. Event Hub streaming path and event-time handling.
5. Data quality, analytics, and dashboard outputs.
6. Security, observability, CI/CD, and operational runbooks.
7. PRE/PRD promotion design and architecture comparison with AWS.

## 7. Cost and architecture guardrails

Provision only the smallest viable DEV footprint. Estimate costs before creating Databricks, Event Hubs, networking, and monitoring resources. Document how each resource is stopped or destroyed. PRE and PRD are design targets until explicitly approved.
