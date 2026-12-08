# ADR-0004 — Small, Deterministic Synthetic Dataset

- **Status:** Accepted
- **Date:** 2026-12-08

## Context

The portfolio must demonstrate end-to-end architecture and engineering practices without requiring large data volumes or unnecessary cloud compute costs.

## Decision

Use a standard-library Python generator with deterministic seed and a default 970-row relational batch dataset:
- 80 customers
- 40 products
- 200 orders
- 300 order items
- 200 payments
- 150 shipments

Generate order lifecycle events into a separate JSONL file (645 events by default) for streaming demonstrations.

## Consequences

- Small volumes are sufficient to validate ingestion, schema handling, relationships, transformations, data quality, and analytics.
- The portfolio is not a throughput or large-scale performance benchmark.
- The same logical records can feed both cloud implementations.
- Data is synthetic and reproducible.
- Generated output files are not committed; only generator code, tests, schemas, and documentation are versioned.
