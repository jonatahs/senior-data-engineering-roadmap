# ADR-0002 — Azure Lakehouse and Separate Batch/Streaming Paths

- **Status:** Proposed baseline; validate during implementation
- **Date:** 2026-12-08

## Context

The platform needs periodic operational extracts and continuously produced order/payment events. These workloads have different triggering, latency, checkpointing, replay, and failure-handling requirements.

## Decision

Use ADLS Gen2 as the Azure lake storage target and Delta Lake for the curated Lakehouse tables. Keep batch and streaming ingestion paths distinct:
- Batch: Azure Data Factory orchestrates scheduled file ingestion; Databricks performs data transformations.
- Streaming: Azure Event Hubs receives events; Databricks Structured Streaming consumes and processes them.

Both paths may write to Bronze, but use separate source-aligned tables and then conform data into Silver/Gold.

## Consequences

- The architecture represents both traditional ETL orchestration and event streaming.
- Data contracts and business logic can be shared after ingestion.
- The selected Databricks workspace must support the required external storage and Event Hubs integration.
- Costs and connector/authentication support must be validated before provisioning.
