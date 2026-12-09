# Azure Data Quality

Data quality is a release gate between landing and curated Lakehouse layers. Rules must be measurable, repeatable, and observable.

## Validation stages

| Stage | Checks | Failure behavior |
|---|---|---|
| Before landing / ingestion | File presence, file naming, format, headers, contract version, manifest counts | Fail the ingestion run for structural incompatibility |
| Bronze | Required source metadata, parseability, raw payload preservation | Preserve the raw input; record parse failures for investigation |
| Silver | Types, nullability, controlled values, primary keys, deduplication, foreign keys, event semantics | Quarantine invalid records with rule IDs and source lineage |
| Gold | Business reconciliations, dimensional grain, aggregate consistency, freshness | Block publication of affected Gold outputs until resolved |

The current Python validator is an offline reference implementation of source contract v1.0.0. It can be run before cloud resources exist:

~~~bash
python shared/data-contracts/validate_dataset.py
python -m unittest discover -s shared/data-contracts/tests -v
~~~

## Rule catalogue

- **Completeness:** required identifiers, timestamps, amounts, and business attributes are present.
- **Validity:** timestamps are UTC ISO 8601; decimal values have at most two fractional digits; quantities are positive; statuses and codes belong to controlled sets.
- **Uniqueness:** source primary keys are unique at their declared grain. For order lines, the key is (order_id, order_line_id).
- **Referential integrity:** each order references a customer; each order line references an order and product; payments, shipments, and events reference existing orders.
- **Financial reconciliation:** each line's gross and net values reconcile; order merchandise and discounts match line totals; order total equals gross less discounts plus shipping and tax; generated payment amount matches order total.
- **Lifecycle consistency:** order, payment, shipment, and event states are coherent. The initial generator emits one payment per order and zero or one shipment per order.
- **Event integrity:** event IDs are unique; payload shape is specific to event type; producer time cannot precede event time; event IDs and referenced payment/shipment records resolve.
- **Manifest reconciliation:** declared entity counts and batch/stream totals equal the records actually read.

## Quarantine and recovery policy

1. Do not silently discard malformed files or records.
2. Structural incompatibility (missing/renamed columns, unsupported contract version, malformed JSONL envelope) fails the ingestion batch before publishing curated data.
3. Row-level failures in Silver should be written to a quarantine dataset with source_file, source_record_id or line number, ingested_at, rule_id, failure_reason, and the original payload.
4. Referential failures may be classified as late-arriving only when an explicit bounded waiting/reprocessing policy exists; otherwise they are invalid.
5. Reprocessing must be idempotent. A corrected source file should be replayable without duplicating Bronze, Silver, or Gold records.

## Metrics and operational gates

Track at minimum:

- input, accepted, rejected, and quarantined record counts;
- duplicate-key and orphan-reference counts;
- schema/contract version and validation outcome;
- amount reconciliation failures;
- event processing latency (p50/p95), late-event count, and duplicate-event count;
- freshness of each Silver and Gold output.

Initial release gates:

- zero structural contract violations;
- zero unresolved primary-key violations in curated data;
- zero unexplained financial reconciliation differences;
- every quarantined record has a rule ID and source lineage;
- Gold publication is blocked when its critical checks fail.

Cloud-specific implementation will map these rules to Databricks expectations or validation jobs and send operational metrics to Azure Monitor. The shared contract and rule semantics remain cloud-neutral.
