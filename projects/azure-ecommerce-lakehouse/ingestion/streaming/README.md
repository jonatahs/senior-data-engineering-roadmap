# Azure Streaming Ingestion

Candidate path: event producers → Azure Event Hubs → Databricks Structured Streaming → Delta Lake.

Document event schema, partition key, throughput assumptions, checkpointing, event time, late events, deduplication, replay, poison messages, and end-to-end latency.

A near-real-time file delivery pattern and direct event-stream consumption are distinct designs; document which one is implemented.
