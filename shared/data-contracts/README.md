# Shared E-commerce Data Contracts

This directory defines the source-data contract shared by the Azure and AWS implementations.

## Contract v1.0.0

The machine-readable contract is [contracts/ecommerce-source-contract.v1.json](contracts/ecommerce-source-contract.v1.json). It reflects the actual generated files from shared/data-generator/sample-data/ and is compatible with generator version 1.0.0.

| Source | Format | Grain | Default rows |
|---|---|---|---:|
| customers | CSV | One row per customer | 80 |
| products | CSV | One row per product | 40 |
| orders | CSV | One row per order | 200 |
| order_items | CSV | One row per order line | 300 |
| payments | CSV | One generated payment attempt per order | 200 |
| shipments | CSV | One row per generated shipment | 150 |
| order_events | JSON Lines | One row per immutable lifecycle event | 645 |

The batch set contains 970 rows. The event file is a separate finite input for streaming demonstrations; it contains 645 events. These figures are a functional sample, not a throughput benchmark.

## Serialization and semantic types

- CSV files are UTF-8 with a header row. The source representation is text; the contract defines the logical type to apply during ingestion.
- Monetary fields use decimal semantics with two fractional digits. Do not parse currency amounts through binary floating-point.
- Boolean CSV values are serialized as True or False.
- Timestamps are ISO 8601 UTC values ending in Z. Empty timestamps are allowed only for fields explicitly marked nullable.
- JSONL contains one complete JSON event per non-empty line. The event envelope is fixed; payload fields are specific to event_type.
- Currency is BRL in contract v1.0.0.

## Quality rules enforced locally and in CI

The validator checks:

1. Required columns, column order, field types, formats, nullability, and controlled values.
2. Primary-key uniqueness, including the composite (order_id, order_line_id) key.
3. Foreign-key integrity across customers, products, orders, order items, payments, shipments, and events.
4. Positive quantities, non-negative monetary values, and exact decimal reconciliation.
5. Order-item line totals, order totals, and payment-to-order amount consistency.
6. Order, payment, shipment, and event lifecycle consistency.
7. Event ID uniqueness, event payload shape, event-time validity, producer-time ordering, and event references.
8. Manifest counts against the actual CSV and JSONL record counts.

## Run the validator

From the repository root:

~~~bash
python shared/data-contracts/validate_dataset.py
python -m unittest discover -s shared/data-contracts/tests -v
~~~

To validate a newly generated dataset:

~~~bash
python shared/data-generator/generator.py --output-dir shared/data-generator/output --seed 42
python shared/data-contracts/validate_dataset.py --dataset-dir shared/data-generator/output
~~~

The validator exits with code 0 when all checks pass and 1 when any contract or quality issue is found. It uses only the Python standard library.

## Versioning and compatibility

- Patch: editorial clarification or a correction that does not change the accepted data shape or meaning.
- Minor: additive, backward-compatible fields or enum values after consumer impact is reviewed.
- Major: breaking changes such as removing or renaming fields, changing field meaning/type, changing primary-key grain, or changing event semantics.
- Every contract change must update fixtures, tests, the generator when relevant, and both cloud implementations.
- Unknown source fields are rejected by v1 validation until explicitly introduced in a reviewed contract version.
- Ingestion-generated metadata such as source_file, batch_id, and ingested_at belongs to the landing/Bronze layer. It is not part of the source contract unless the producer emits it.

order_events.jsonl is a finite source file. A later streaming implementation will publish its records to Event Hubs or Kinesis; actual broker delivery can be out of order and must not inherit the file-order assumption as a processing guarantee.
