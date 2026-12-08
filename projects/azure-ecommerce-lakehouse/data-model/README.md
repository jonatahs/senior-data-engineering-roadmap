# Azure E-commerce Lakehouse — Logical Data Model

**Status:** Initial logical model  
**Data:** Synthetic only  
**Time standard:** UTC timestamps; currency represented with ISO 4217 codes.

## 1. Model overview

The platform uses a shared e-commerce business model. Azure and AWS implementations will use the same business meaning and canonical field definitions, while physical storage and orchestration remain cloud-specific.

### Batch entities

| Entity | Grain | Primary key | Purpose |
|---|---|---|---|
| customers | One row per customer | customer_id | Customer profile attributes, without direct personal identifiers |
| products | One row per product | product_id | Product catalog and category attributes |
| orders | One row per order | order_id | Order header, customer, channel, status, and totals |
| order_items | One row per order line | order_id + order_line_id | Products, quantities, prices, and discounts within an order |
| payments | One row per payment attempt/transaction | payment_id | Payment method, outcome, amount, and timestamps |
| shipments | One row per shipment | shipment_id | Carrier and fulfillment milestones |

### Streaming entity

| Entity | Grain | Primary key | Purpose |
|---|---|---|---|
| order_events | One row per emitted business event | event_id | Immutable order/payment lifecycle events |

## 2. Relationships

- One customer can place many orders.
- One order contains one or more order items.
- One product can appear in many order items.
- One order can have multiple payment attempts.
- One order can have zero or more shipments.
- One order can produce many lifecycle events.

Use foreign-key checks in Silver/Gold even when the underlying Delta tables do not enforce traditional relational foreign keys.

## 3. Canonical fields

### customers
- `customer_id`: string, primary key.
- `created_at`: timestamp UTC.
- `country_code`, `region_code`, `city_code`: synthetic geography attributes.
- `acquisition_channel`: controlled business value.
- `customer_segment`: controlled business value.
- `is_active`: boolean.
- `updated_at`: timestamp UTC.

No real name, email, address, phone number, or other direct identifier is needed.

### products
- `product_id`: string, primary key.
- `sku`: string, unique business identifier.
- `product_name`: synthetic label.
- `category`, `brand`: controlled descriptive attributes.
- `unit_price`: decimal.
- `currency_code`: ISO 4217 code.
- `is_active`: boolean.
- `updated_at`: timestamp UTC.

### orders
- `order_id`: string, primary key.
- `customer_id`: string, reference to customers.
- `order_created_at`: timestamp UTC.
- `order_status`: CREATED, PAID, PROCESSING, SHIPPED, DELIVERED, or CANCELLED.
- `sales_channel`: controlled business value.
- `currency_code`: ISO 4217 code.
- `merchandise_gross_amount`: decimal.
- `discount_amount`: decimal.
- `shipping_amount`: decimal.
- `tax_amount`: decimal.
- `order_total_amount`: decimal.
- `updated_at`: timestamp UTC.

### order_items
- `order_id`: string, part of composite primary key.
- `order_line_id`: integer, part of composite primary key.
- `product_id`: string, reference to products.
- `quantity`: positive integer.
- `unit_price`: decimal.
- `line_discount_amount`: decimal.
- `line_gross_amount`: decimal, quantity multiplied by unit price.
- `line_net_amount`: decimal, gross less line discount.

### payments
- `payment_id`: string, primary key for a payment attempt/transaction.
- `order_id`: string, reference to orders.
- `payment_at`: timestamp UTC.
- `payment_method`: controlled business value.
- `payment_status`: PENDING, AUTHORIZED, CAPTURED, DECLINED, REFUNDED, or VOIDED.
- `amount`: decimal.
- `currency_code`: ISO 4217 code.
- `updated_at`: timestamp UTC.

### shipments
- `shipment_id`: string, primary key.
- `order_id`: string, reference to orders.
- `carrier_code`: synthetic carrier.
- `shipped_at`: timestamp UTC, nullable before shipment.
- `delivered_at`: timestamp UTC, nullable before delivery.
- `shipment_status`: PENDING, SHIPPED, IN_TRANSIT, DELIVERED, LOST, or RETURNED.
- `updated_at`: timestamp UTC.

### order_events
- `event_id`: string, globally unique event identifier.
- `event_type`: order.created, order.paid, order.cancelled, order.shipped, order.delivered, payment.authorized, payment.captured, or payment.failed.
- `event_version`: integer schema version.
- `order_id`: string.
- `event_time`: timestamp UTC when the business event occurred.
- `producer_time`: timestamp UTC when the producer emitted the event.
- `producer`: source application identifier.
- `payload`: structured event attributes.
- `ingested_at`: timestamp assigned by the ingestion process.

## 4. Initial analytical model

Proposed Gold dimensional model:

- Dimensions: `dim_customer`, `dim_product`, `dim_date`, `dim_channel`.
- Facts: `fact_order`, `fact_order_item`, `fact_payment_attempt`, `fact_shipment`, `fact_order_event`.
- Aggregates: `agg_daily_sales`, `agg_product_performance`, `agg_payment_performance`, `agg_fulfillment_performance`.

The grain of each fact must be documented explicitly. Do not join facts of different grains and then aggregate monetary measures without controlling fan-out.

## 5. Data lifecycle and metadata

Bronze records should retain source context such as:
- `source_system`
- `source_file` or source event identifier
- `ingested_at`
- `batch_id` or streaming checkpoint context
- `schema_version`

Silver standardizes types, timestamps, status values, keys, and duplicates. Gold contains curated facts, dimensions, and business aggregates.

## 6. Data quality rules

- Primary keys must be present and unique at the declared grain.
- Foreign keys must resolve or be explicitly classified as late-arriving.
- Monetary amounts must be non-negative unless a documented adjustment/refund model requires otherwise.
- Quantities must be greater than zero.
- Currency codes and status values must be from approved sets.
- Event IDs must be unique after deduplication.
- Event time must be valid; late-arriving events must be handled by an explicit policy.
- Order totals must reconcile with line, discount, shipping, and tax amounts according to the agreed business formula.

See [Business Metrics](business-metrics.md) for metric definitions.
