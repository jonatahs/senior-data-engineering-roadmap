# ADR-0001 — Shared E-commerce Business Domain

- **Status:** Accepted as initial portfolio baseline
- **Date:** 2026-12-08

## Context

The portfolio contains separate Azure and AWS implementations. To compare cloud architectures fairly, both projects need the same business scenario, entity definitions, event semantics, and analytical metric definitions.

## Decision

Use one fictional e-commerce domain and shared, versioned data contracts for customers, products, orders, order items, payments, shipments, and order lifecycle events. Generate synthetic data only. Keep cloud-specific infrastructure and deployment code in each project's directory.

## Consequences

- Cross-cloud outputs can be compared using common business semantics.
- Data generator and contracts can be reused.
- Cloud-specific physical formats and ingestion implementations may differ, but semantic differences must be documented.
- No real customer data or personal identifiers are required.
