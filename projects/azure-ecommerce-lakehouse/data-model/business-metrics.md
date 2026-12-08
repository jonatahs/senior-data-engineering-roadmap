# Business Metrics and Definitions

**Status:** Initial definitions for the e-commerce portfolio.  
All monetary metrics must be grouped by currency; do not add amounts from different currencies without a documented FX conversion.

| Metric | Initial definition | Important filter / caveat |
|---|---|---|
| Orders created | Distinct order IDs created in the selected time window | Use order creation time |
| Paid orders | Distinct orders with a successful captured payment | Payment success must not be inferred solely from order status |
| Cancelled orders | Distinct orders whose final order status is CANCELLED | Define the as-of time for status |
| Gross merchandise value (GMV) | Sum of order-item quantity × unit price | Exclude cancelled orders; before discounts, shipping, and tax |
| Net merchandise sales | Sum of line gross amount minus line discounts | Exclude cancelled orders; refunds/returns handled separately until modeled |
| Average order value (AOV) | Net merchandise sales divided by distinct eligible orders | Use the same order eligibility and currency scope in numerator and denominator |
| Payment approval rate | Successful payment attempts divided by completed payment attempts | Exclude PENDING attempts; report attempt-level and order-level rates separately if needed |
| Fulfillment lead time | Delivered timestamp minus the chosen start milestone | Initial baseline: paid timestamp to delivered timestamp for delivered shipments |
| Event processing latency | Ingestion timestamp minus event time | Report distribution (p50/p95), not only average; account for clock skew |

## Reporting dimensions

- Date (UTC business date initially).
- Product and category.
- Customer segment and synthetic geography.
- Sales channel.
- Payment method and status.
- Order status.
- Carrier and fulfillment status.

## Definition governance

If a metric definition changes, update this file, the relevant SQL/Gold implementation, tests, and release notes together. Record material changes as an architecture or metric decision.
