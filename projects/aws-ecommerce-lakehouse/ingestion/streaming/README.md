# AWS Streaming Ingestion

Candidate path: event producers → Kinesis Data Streams → Firehose delivery to S3 → Databricks incremental file ingestion.

An alternative direct stream-consumption design may be evaluated if supported by the selected Databricks workspace and networking model.

Document event schema, partition key, throughput, ordering, checkpointing, delivery guarantees, deduplication, replay, poison messages, and latency.
