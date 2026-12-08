# Shared Synthetic E-commerce Data Generator

A small, deterministic data generator shared by the Azure and AWS Lakehouse projects.

## Dataset size

The default configuration creates **970 relational batch records**:

| Entity | Records |
|---|---:|
| Customers | 80 |
| Products | 40 |
| Orders | 200 |
| Order items | 300 |
| Payments | 200 |
| Shipments | 150 |
| **Batch total** | **970** |

Order lifecycle events are written separately for streaming labs. The default scenario generates **645 JSONL events**. This is a compact functional dataset designed to demonstrate end-to-end data engineering patterns, not a performance benchmark.

## Output layout

Running the generator creates:

```text
output/
├── batch/
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   ├── payments.csv
│   └── shipments.csv
├── streaming/
│   └── order_events.jsonl
└── manifest.json
```

- **CSV files:** batch ingestion sources for ADF and S3-based ingestion.
- **JSONL events:** one event per line, suitable for publishing to Event Hubs or Kinesis.
- **Manifest:** seed, generator version, and record counts.

All records are synthetic. No real names, email addresses, phone numbers, payment-card data, or customer identifiers are generated.

## Requirements

- Python 3.10 or later.
- No third-party Python dependencies.

## Generate the default dataset

From this directory:

```bash
python generator.py
```

Or choose an output directory and seed:

```bash
python generator.py --output-dir ./output --seed 42
```

Example with smaller volumes:

```bash
python generator.py \
  --output-dir ./output-small \
  --seed 7 \
  --customers 20 \
  --products 10 \
  --orders 50 \
  --order-items 75 \
  --shipments 35
```

The seed makes generation reproducible. The same parameters and seed produce the same records.

## Run tests

From this directory:

```bash
python -m unittest discover -s tests -v
```

Tests cover default record counts, seed reproducibility, referential integrity, unique identifiers, item allocation, event ordering, output files, and invalid parameters.

## Data design

The batch entities are customers, products, orders, order items, payments, and shipments. Events include:

- `order.created`
- `payment.captured`
- `order.shipped`
- `order.delivered`
- `order.cancelled`

Events contain an event ID, event type/version, order ID, event time, producer time, producer, and a structured payload. The generator sorts the output JSONL file by event time for easier local inspection; a real streaming system must still handle out-of-order delivery.

## Modeling assumptions

- Currency is BRL and monetary values are generated with decimal arithmetic.
- All timestamps are UTC.
- Each order has at least one order item.
- Payment, shipment, and event records reference existing orders.
- The 150 default shipments correspond to orders in SHIPPED or DELIVERED state.
- The generator creates lifecycle events consistent with the generated order status.
- The event file is a finite event collection. A later streaming lab will publish these events to Event Hubs/Kinesis and consume them with Structured Streaming.

## Important

Generated files under `output/` are intentionally excluded from Git. Commit the generator, tests, and documentation; regenerate the synthetic files locally or in the pipeline.
