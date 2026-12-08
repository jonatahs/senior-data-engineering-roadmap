# Azure E-commerce Lakehouse — Requirements

The approved initial dataset scale is intentionally small: approximately 1,000 relational batch records, plus a separate finite JSONL event set for streaming demonstrations.

See the [shared generator](../../../../shared/data-generator/README.md) for the default record counts, reproducible generation instructions, and schema assumptions.

The goal is to validate the complete engineering lifecycle—ingestion, transformations, data quality, batch/streaming processing, orchestration, security, deployment, and observability—not to benchmark high-volume throughput.
