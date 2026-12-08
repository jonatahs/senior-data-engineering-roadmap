# Azure E-commerce Lakehouse — Requirements

**Status:** Initial project baseline  
**Scope:** Educational portfolio implementation; not a production deployment.

## 1. Business context

A fictional online retailer needs a consolidated analytical platform for sales, customer, product, payment, fulfillment, and order-lifecycle reporting. Source data arrives in two patterns:

- **Batch:** periodic extracts/snapshots from operational entities.
- **Streaming:** order and payment lifecycle events produced as business actions happen.

The platform must preserve raw data, create curated datasets, and provide trustworthy analytical outputs.

## 2. Business questions

The platform should answer:

1. How many orders are created, paid, cancelled, shipped, and delivered over time?
2. What are gross merchandise value, net merchandise sales, and average order value?
3. Which products and categories contribute most to sales?
4. How does payment approval rate vary by method and period?
5. How long does fulfillment take from payment to delivery?
6. How much time elapses between an operational event occurring and becoming available for analysis?

Metric definitions are maintained in [Business Metrics](../data-model/business-metrics.md).

## 3. Functional requirements

### FR-01 — Synthetic data generation
Generate reproducible, fictional data for customers, products, orders, order items, payments, shipments, and order events. The generator must support configurable volume and seed.

### FR-02 — Batch ingestion
Ingest periodic extracts to the lake. The initial cost-conscious implementation may use generated CSV/JSON files as source extracts. A database source such as PostgreSQL or SQL Server can be added as an extension to exercise Self-hosted Integration Runtime.

### FR-03 — Incremental processing
Support initial loads and incremental loads using a documented watermark or change-capture strategy. Re-running the same batch must not create duplicate business records.

### FR-04 — Streaming ingestion
Ingest order lifecycle and payment events through Azure Event Hubs. Preserve the original event payload and ingestion metadata.

### FR-05 — Lakehouse layers
Implement Bronze, Silver, and Gold Delta tables:
- **Bronze:** append-oriented raw records with ingestion metadata.
- **Silver:** typed, standardized, deduplicated, and validated entities.
- **Gold:** business-ready facts, dimensions, and aggregate datasets.

### FR-06 — Data quality
Validate required fields, uniqueness, valid references, accepted enumerations, non-negative amounts, positive quantities, event IDs, and timestamp consistency. Invalid records must be traceable and quarantined rather than silently discarded.

### FR-07 — Analytics
Publish datasets for daily sales, product performance, payment outcomes, order status, and fulfillment lead time.

### FR-08 — Orchestration
Use Azure Data Factory for scheduled batch orchestration and Databricks Jobs/Workflows for processing dependencies where appropriate. Use Event Hubs and Structured Streaming for the event path.

### FR-09 — Governance and security
Apply least privilege, managed identities where supported, secret management, encryption, and catalog-level access controls. No real personal data is required.

### FR-10 — CI/CD and IaC
Use Terraform to provision infrastructure and GitHub Actions to validate and deploy code/configuration. Use federated identity (OIDC) when supported. Do not store cloud credentials in Git.

### FR-11 — Environment lifecycle
Define DEV, PRE, and PRD configurations. The initial implementation provisions DEV only; PRE and PRD remain documented/configured until cost and isolation decisions are approved.

### FR-12 — Observability and operations
Capture pipeline/job outcomes, duration, records read/written, rejected records, event lag, and cost-relevant signals. Document retry, replay, and recovery procedures.

## 4. Non-functional requirements

- **Reproducibility:** same generator seed and configuration produce repeatable datasets.
- **Idempotency:** reprocessing a batch or replaying an event does not double-count business facts.
- **Traceability:** records can be traced from source file/event to curated output.
- **Schema management:** changes are versioned and compatibility rules are documented.
- **Recoverability:** checkpoints, watermarks, and replay instructions are documented.
- **Security:** no secrets, credentials, or genuine customer data in the repository.
- **Cost awareness:** small development volumes by default; paid resources are created only after reviewing cost and teardown steps.
- **Portability:** the business entities and contracts are cloud-neutral; cloud deployment code remains provider-specific.

## 5. Initial source strategy

### Batch
The first iteration uses generated CSV/JSON extracts placed in a controlled source/landing location. ADF copies them into the ADLS landing/raw area. This avoids requiring a permanently running database and keeps the first iteration cost-conscious.

A later extension can add PostgreSQL or SQL Server as an operational source, including Self-hosted IR if the source is private/on-premises.

### Streaming
The initial streaming design uses Event Hubs for order and payment events and Databricks Structured Streaming for ingestion/processing. The exact connector/authentication path will be validated against the selected Azure Databricks workspace edition before deployment.

## 6. Out of scope for the first MVP

- Real customer PII or production integrations.
- Three continuously running cloud environments.
- Multi-region disaster recovery.
- Sub-second, hard real-time SLAs.
- Complex enterprise master data management.
- Full payment-card processing or PCI data.

## 7. Definition of done

The MVP is complete only when:
- Synthetic inputs and event contracts are documented.
- Batch and streaming paths run and have validation evidence.
- Bronze/Silver/Gold outputs are demonstrated.
- Quality checks and idempotent replay are tested.
- Terraform configuration is validated and the DEV infrastructure lifecycle is documented.
- CI checks pass and deployment evidence is recorded.
- Monitoring, failure handling, estimated costs, and teardown are documented.

A planned component must not be described as deployed or operational until evidence is committed.
