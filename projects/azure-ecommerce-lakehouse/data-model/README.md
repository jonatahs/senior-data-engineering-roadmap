# Azure E-commerce Lakehouse — Logical Data Model

**Status:** Initial logical model aligned to source contract v1.0.0  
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
| payments | One row per generated payment attempt in source v1.0.0 | payment_id | Payment method, outcome, amount, and timestamps |
| shipments | One row per generated shipment | shipment_id | Carrier and fulfillment milestones |

### Streaming entity

| Entity | Grain | Primary key | Purpose |
|---|---|---|---|
| order_events | One row per emitted business event | event_id | Immutable order/payment lifecycle events |

## 2. Relationships

- One customer can place many orders.
- One order contains one or more order items.
- One product can appear in many order items.
- The initial source dataset creates exactly one payment attempt per order; the broader business domain can support multiple attempts.
- One order can have zero or one shipment in source contract v1.0.0.
- One order can produce many lifecycle events.

Use referential-integrity checks in Silver/Gold even when the underlying Delta tables do not enforce traditional relational foreign keys.

## 3. Source contract v1.0.0

The exact CSV headers, logical types, controlled values, nullability, keys, and event payload definitions are maintained in the [shared source-data contract](../../../../shared/data-contracts/README.md). The source files are intentionally small fixtures; this section records the business meaning of their fields.

### customers

- customer_id: string, primary key.
- created_at, updated_at: UTC timestamps.
- country_code: country code; v1.0.0 uses BR.
- state_code, city_code: synthetic geography attributes.
- acquisition_channel: controlled acquisition value.
- customer_segment: new, returning, or vip.
- is_active: boolean.

No real name, email, address, phone number, or other direct identifier is needed.

### products

- product_id: string, primary key.
- sku: string, unique business identifier.
- product_name: synthetic label.
- category, brand: controlled descriptive attributes.
- unit_price: decimal with two fractional digits.
- currency_code: ISO 4217 code; v1.0.0 uses BRL.
- is_active: boolean.
- updated_at: UTC timestamp.

### orders

- order_id: string, primary key.
- customer_id: string, reference to customers.
- order_created_at, updated_at: UTC timestamps.
- order_status: CREATED, PAID, SHIPPED, DELIVERED, or CANCELLED.
- sales_channel: controlled business value.
- currency_code: BRL in source v1.0.0.
- merchandise_gross_amount, discount_amount, shipping_amount, tax_amount, order_total_amount: decimal with two fractional digits.

Source total formula:

~~~text
order_total_amount = merchandise_gross_amount - discount_amount + shipping_amount + tax_amount
~~~

### order_items

- order_id: string, part of composite primary key and reference to orders.
- order_line_id: positive integer, part of composite primary key.
- product_id: string, reference to products.
- quantity: positive integer.
- unit_price, line_gross_amount, line_discount_amount, line_net_amount: decimal with two fractional digits.
- line_gross_amount = quantity × unit_price.
- line_net_amount = line_gross_amount - line_discount_amount.

### payments

- payment_id: string, primary key.
- order_id: string, reference to orders.
- payment_created_at: UTC timestamp.
- payment_resolved_at: nullable UTC timestamp for unresolved attempts.
- payment_method: credit_card, pix, or boleto.
- payment_status: PENDING, CAPTURED, or VOIDED in the generated source.
- amount: decimal; equals the order total in source v1.0.0.
- currency_code: BRL in source v1.0.0.

### shipments

- shipment_id: string, primary key.
- order_id: string, reference to orders.
- carrier_code: synthetic carrier identifier.
- shipped_at: UTC timestamp.
- delivered_at: nullable UTC timestamp.
- shipment_status: IN_TRANSIT or DELIVERED in source v1.0.0.
- updated_at: UTC timestamp.

### order_events

- event_id: string, globally unique event identifier.
- event_type: order.created, payment.captured, order.shipped, order.delivered, or order.cancelled in source v1.0.0.
- event_version: positive integer schema version.
- order_id: string, reference to orders.
- event_time: UTC timestamp when the business event occurred.
- producer_time: UTC timestamp when the producer emitted the event.
- producer: source application identifier.
- payload: structured attributes defined by event type.

The source event does not contain ingested_at; the ingestion process adds that metadata. The JSONL file is sorted by event time for inspection, but a real message broker does not guarantee the same order.

## 4. Initial analytical model

Proposed Gold dimensional model:

- Dimensions: dim_customer, dim_product, dim_date, dim_channel.
- Facts: fact_order, fact_order_item, fact_payment_attempt, fact_shipment, fact_order_event.
- Aggregates: agg_daily_sales, agg_product_performance, agg_payment_performance, agg_fulfillment_performance.

The grain of each fact must be documented explicitly. Do not join facts of different grains and then aggregate monetary measures without controlling fan-out.

## 5. Data lifecycle and metadata

Bronze records should retain source context and ingestion metadata such as:

- source_system
- source_file or source event identifier
- ingested_at
- batch_id or streaming checkpoint context
- schema_version

Silver standardizes types, timestamps, status values, keys, duplicates, and late-arriving references. Gold contains curated facts, dimensions, and business aggregates.

## 6. Data quality rules

- Primary keys must be present and unique at the declared grain.
- Foreign keys must resolve or be explicitly classified as late-arriving.
- Monetary amounts must be non-negative and represented as decimals.
- Quantities must be greater than zero.
- Currency codes and status values must be from approved sets.
- Event IDs must be unique after deduplication.
- Event time must be valid; late-arriving events must be handled by an explicit policy.
- Order totals must reconcile with line, discount, shipping, and tax amounts according to the agreed business formula.

See [Business Metrics](business-metrics.md) for metric definitions and [Shared Data Contracts](../../../../shared/data-contracts/README.md) for executable source validation.
