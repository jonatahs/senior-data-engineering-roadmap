# ADR-0005 — Versioned Source Data Contracts and Quality Gate

- **Status:** Accepted
- **Date:** 2026-12-09

## Context

The Azure and AWS implementations must consume the same synthetic e-commerce source data. A logical data model alone does not guarantee that file headers, serialized types, event payloads, nullability, or controlled values remain consistent. The first generated files also exposed differences between the documented model and the actual CSV headers.

## Decision

Adopt a versioned, cloud-neutral source-data contract in shared/data-contracts/contracts/ and validate the sample dataset with a Python standard-library validator.

Contract v1.0.0 aligns to generator v1.0.0 and defines:
- the six batch CSV entities and their exact source fields;
- the order event JSONL envelope and event-type-specific payloads;
- logical types, nullability, keys, formats, and controlled values;
- relationship, lifecycle, manifest, and financial reconciliation rules.

The validator runs locally and in GitHub Actions. Azure and AWS implementations must preserve the same business meaning and source contract, even if their physical landing and processing technologies differ.

## Alternatives considered

1. **Documentation-only schemas:** rejected because they cannot prevent drift or fail a pipeline.
2. **Cloud-specific validation as the source of truth:** rejected because Azure and AWS could silently diverge.
3. **Third-party validation dependency at this stage:** deferred to keep local setup and CI lightweight; the first validator uses Python's standard library.

## Consequences

- Contract violations can be detected before cloud ingestion.
- The contract becomes an explicit compatibility boundary shared by both projects.
- Breaking source changes require a reviewed major contract version and coordinated consumer updates.
- Databricks-specific expectations and quarantine tables will be implemented later while retaining the same rule semantics.
