# Senior Data Engineering Roadmap — 18 Weeks

**Focus:** Microsoft Azure and AWS  
**Study commitment:** 4 hours per weekday  
**Weekly review:** light review on weekends  
**Parallel priority:** continue the AWS certification course and active job search.

## Daily routine

| Time | Activity | Duration |
|---|---|---:|
| 09:00–10:00 | Theory and fundamentals | 1h |
| 10:00–11:00 | Architecture and real-world scenarios | 1h |
| 11:00–12:00 | Hands-on lab | 1h |
| 12:00–12:30 | Interview questions | 30m |
| 12:30–13:00 | Job search and networking | 30m |

## Weekly cadence

- **Monday:** fundamentals and concepts.
- **Tuesday:** internal mechanisms and deeper study.
- **Wednesday:** architecture and real-world scenarios.
- **Thursday:** hands-on implementation.
- **Friday:** troubleshooting, review, and mock interview.

## Stage 1 — Azure Data Engineering (Weeks 1–4)

### Week 1 — Azure Data Factory fundamentals
- ADF architecture, pipelines, activities, and triggers.
- Linked Services and Datasets.
- Integration Runtime: Azure, Self-hosted, and Azure-SSIS.
- Parameters, variables, monitoring, and pipeline execution.

**Deliverable:** build an ingestion pipeline with different source types.

### Week 2 — Azure Data Factory advanced
- Metadata-driven pipelines.
- Incremental ingestion, watermark, and processing control.
- Lookup, ForEach, Get Metadata.
- Error handling, retries, dependencies, and conditional execution.
- ADF integration with Databricks.

**Deliverable:** parameterized multi-table ingestion with incremental control.

### Week 3 — Azure Synapse Analytics
- Synapse architecture.
- Dedicated SQL Pool and Serverless SQL Pool.
- Apache Spark Pools.
- Data distribution and integration with ADLS Gen2 and ADF.

**Deliverable:** design an analytical architecture using Synapse and ADLS.

### Week 4 — Synapse performance and optimization
- MPP architecture.
- Hash, Round Robin, and Replicated distribution.
- Partitioning, data skew, data movement, statistics, and query optimization.
- Strategies for large fact tables.

**Deliverable:** justify table distribution choices for a large data warehouse.

## Stage 2 — Databricks and distributed processing (Weeks 5–7)

### Week 5 — Apache Spark
- Spark architecture: Driver, Executors, Jobs, Stages, Tasks, and DAG.
- Lazy execution, transformations, and actions.
- Partitions, Spark SQL, and PySpark DataFrames.

**Deliverable:** implement distributed processing with PySpark.

### Week 6 — Spark advanced
- Shuffle, repartition, coalesce.
- Broadcast Join and Sort Merge Join.
- Data skew, cache, persist, and Adaptive Query Execution (AQE).
- Performance diagnosis and optimization.

**Deliverable:** identify and optimize bottlenecks in a PySpark workload.

### Week 7 — Delta Lake and Databricks
- Delta Lake, ACID transactions, Time Travel, and MERGE.
- OPTIMIZE, VACUUM, Z-Ordering, and Liquid Clustering.
- Unity Catalog, permissions, and governance.
- Medallion architecture, Auto Loader, and Lakeflow/Delta Live Tables.

**Deliverable:** implement a Bronze, Silver, and Gold pipeline with Delta Lake.

## Stage 3 — AWS Data Engineering (Weeks 8–11)

### Week 8 — Amazon S3
- Buckets, objects, storage classes, versioning, and lifecycle policies.
- Event Notifications and EventBridge.
- Performance, prefix strategy, multipart upload, and byte-range fetch.

**Deliverable:** design event-driven ingestion using S3.

### Week 9 — AWS security
- IAM users, groups, roles, policies, and least privilege.
- AWS KMS, SSE-S3, SSE-KMS, encryption at rest and in transit.
- Envelope encryption, CloudTrail, and audit.

**Deliverable:** design secure storage with encryption and controlled permissions.

### Week 10 — AWS Glue and Athena
- Glue Data Catalog, Crawlers, Jobs, and Spark on Glue.
- DynamicFrames, Athena, partitioning, Parquet, and ORC.
- Query optimization.

**Deliverable:** build an ETL pipeline with Glue, Catalog, and Athena.

### Week 11 — EMR, Redshift, and Lake Formation
- Amazon EMR and Redshift.
- Data warehouse architecture and Redshift Spectrum.
- Distribution and sort keys.
- Lake Formation and data lake governance.

**Deliverable:** design an end-to-end AWS analytical architecture.

## Stage 4 — Platform engineering and streaming (Weeks 12–14)

### Week 12 — CI/CD and Azure DevOps
- Git, branching strategies, pull requests, YAML pipelines, build, and release.
- CI versus CD.
- Deployment of notebooks and data pipelines.
- Dev, QA, and Production environments.
- Secrets, variables, and GitHub Actions.

**Deliverable:** create a CI/CD pipeline for a data solution.

### Week 13 — Terraform and Infrastructure as Code
- Providers, resources, variables, outputs, and modules.
- State, remote state, plan, apply, destroy, and workspaces.
- Azure and AWS infrastructure provisioning.

**Deliverable:** provision data-platform resources with Terraform.

### Week 14 — Apache Kafka and streaming
- Brokers, topics, partitions, producers, and consumers.
- Consumer groups, offsets, replication, retention, and delivery semantics.
- Event-driven architecture and Structured Streaming.

**Deliverable:** implement an event pipeline with Kafka and streaming processing.

## Stage 5 — Architecture, governance, and quality (Weeks 15–16)

### Week 15 — Data architecture
- Data Lake, Data Warehouse, Lakehouse, and Medallion.
- Data Mesh, batch versus streaming, Lambda and Kappa architectures.
- Star Schema, Snowflake Schema, and data contracts.
- Scalability and architectural trade-offs.

**Deliverable:** design and justify an enterprise data architecture.

### Week 16 — Governance and observability
- Data Quality, Data Governance, Data Lineage, and Data Catalog.
- Access control and LGPD considerations.
- Logging, monitoring, alerting, and failure handling.
- SLA, SLO, and FinOps.

**Deliverable:** define quality, governance, and monitoring controls.

## Stage 6 — Senior-level skills and interviews (Weeks 17–18)

### Week 17 — Performance and troubleshooting
- Spark and SQL optimization.
- Infrastructure bottlenecks and processing costs.
- Scalability, concurrency, failures, recovery, and reprocessing.
- Resilience strategies.

**Deliverable:** solve performance and production-failure case studies.

### Week 18 — System Design and technical interviews
- End-to-end architecture design and solution sizing.
- Azure and AWS service selection.
- Trade-offs and troubleshooting scenarios.
- Advanced technical questions and mock interviews.
- Project presentation and technical defense.

**Deliverable:** present and defend a complete data engineering architecture.

## Weekend review

- **Saturday (~1 hour):** 30 minutes of concept review and 30 minutes of technical questions.
- **Sunday (~30 minutes):** review difficulties and plan the next week.
- Keep rest as a priority; weekend review should stay light.

## Definition of done for each topic

A topic is considered complete when you can:
1. Explain it without consulting notes.
2. Draw an architecture that uses it.
3. Implement a practical example.
4. Diagnose common problems and propose solutions.
5. Answer interview questions and defend technical decisions.

## Documentation and portfolio

Every lab should include its objective, concepts, architecture/data flow, implementation, troubleshooting, interview questions, conclusion, and references. Keep a separate concise `CHEAT-SHEET.md` for fast revision.

Never commit credentials, tokens, private keys, connection strings, customer data, or confidential company information. Use synthetic data, environment variables, and secret-management services.

## Guiding principle

Build knowledge that can be explained, implemented, and defended technically — not just a list of technologies on a résumé.
