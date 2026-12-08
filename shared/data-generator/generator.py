#!/usr/bin/env python3
"""Generate a small, deterministic synthetic e-commerce dataset.

The default batch output contains 970 relational records across six CSV files.
Order lifecycle events are written separately as JSON Lines for streaming labs.
Only Python's standard library is required.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Any

GENERATOR_VERSION = "1.0.0"
BASE_TIME = datetime(2026, 1, 1, tzinfo=timezone.utc)

CSV_FIELDS = {
    "customers": [
        "customer_id", "created_at", "country_code", "state_code",
        "city_code", "acquisition_channel", "customer_segment",
        "is_active", "updated_at",
    ],
    "products": [
        "product_id", "sku", "product_name", "category", "brand",
        "unit_price", "currency_code", "is_active", "updated_at",
    ],
    "orders": [
        "order_id", "customer_id", "order_created_at", "order_status",
        "sales_channel", "currency_code", "merchandise_gross_amount",
        "discount_amount", "shipping_amount", "tax_amount",
        "order_total_amount", "updated_at",
    ],
    "order_items": [
        "order_id", "order_line_id", "product_id", "quantity",
        "unit_price", "line_gross_amount", "line_discount_amount",
        "line_net_amount",
    ],
    "payments": [
        "payment_id", "order_id", "payment_created_at", "payment_resolved_at",
        "payment_method", "payment_status", "amount", "currency_code",
    ],
    "shipments": [
        "shipment_id", "order_id", "carrier_code", "shipped_at",
        "delivered_at", "shipment_status", "updated_at",
    ],
}

CATALOG = [
    ("Wireless Headphones", "Electronics"),
    ("Mechanical Keyboard", "Electronics"),
    ("USB-C Hub", "Electronics"),
    ("Smart Speaker", "Electronics"),
    ("Coffee Maker", "Home"),
    ("Desk Lamp", "Home"),
    ("Water Bottle", "Sports"),
    ("Yoga Mat", "Sports"),
    ("Running Backpack", "Sports"),
    ("Notebook Set", "Stationery"),
    ("Travel Mug", "Home"),
    ("Bluetooth Mouse", "Electronics"),
    ("Resistance Bands", "Sports"),
    ("Cookware Set", "Home"),
    ("Reading Light", "Home"),
]

STATE_CODES = ["SP", "RJ", "MG", "PR", "SC", "RS", "BA", "PE"]
ACQUISITION_CHANNELS = ["organic", "paid_search", "social", "referral", "email"]
CUSTOMER_SEGMENTS = ["new", "returning", "vip"]
SALES_CHANNELS = ["web", "mobile_app", "marketplace"]
PAYMENT_METHODS = ["credit_card", "pix", "boleto"]
CARRIERS = ["carrier_alpha", "carrier_beta", "carrier_gamma"]


def money(value: Decimal | int | float) -> str:
    """Return a decimal amount as a stable two-decimal string."""
    return str(Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def iso_utc(value: datetime | None) -> str:
    """Serialize a timestamp in UTC using an ISO-8601 Z suffix."""
    if value is None:
        return ""
    return value.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def random_timestamp(rng: random.Random, start: datetime, days: int) -> datetime:
    return start + timedelta(
        days=rng.randint(0, max(days, 0)),
        seconds=rng.randint(0, 86399),
    )


def validate_parameters(
    customers: int,
    products: int,
    orders: int,
    order_items: int,
    shipments: int,
) -> None:
    if customers < 1:
        raise ValueError("customers must be at least 1")
    if products < 1:
        raise ValueError("products must be at least 1")
    if orders < 1:
        raise ValueError("orders must be at least 1")
    if order_items < orders:
        raise ValueError("order_items must be greater than or equal to orders (at least one item per order)")
    if shipments < 0 or shipments > orders:
        raise ValueError("shipments must be between 0 and orders")
    max_items = orders * min(products, 5)
    if order_items > max_items:
        raise ValueError(f"order_items cannot exceed {max_items} for the selected order/product counts")


def generate_customers(count: int, rng: random.Random) -> list[dict[str, Any]]:
    customers = []
    for index in range(1, count + 1):
        created_at = random_timestamp(rng, BASE_TIME - timedelta(days=365), 365)
        customers.append({
            "customer_id": f"C{index:05d}",
            "created_at": iso_utc(created_at),
            "country_code": "BR",
            "state_code": rng.choice(STATE_CODES),
            "city_code": f"CITY_{rng.randint(1, 30):02d}",
            "acquisition_channel": rng.choice(ACQUISITION_CHANNELS),
            "customer_segment": rng.choice(CUSTOMER_SEGMENTS),
            "is_active": rng.choice([True, True, True, False]),
            "updated_at": iso_utc(created_at),
        })
    return customers


def generate_products(count: int, rng: random.Random) -> list[dict[str, Any]]:
    products = []
    for index in range(1, count + 1):
        name, category = CATALOG[(index - 1) % len(CATALOG)]
        price = Decimal(rng.randint(2500, 250000)) / Decimal("100")
        products.append({
            "product_id": f"P{index:05d}",
            "sku": f"SKU-{index:05d}",
            "product_name": f"{name} {index:03d}",
            "category": category,
            "brand": f"brand_{((index - 1) % 8) + 1:02d}",
            "unit_price": money(price),
            "currency_code": "BRL",
            "is_active": rng.choice([True, True, True, False]),
            "updated_at": iso_utc(BASE_TIME),
        })
    return products


def allocate_order_items(
    order_count: int,
    item_count: int,
    product_count: int,
    rng: random.Random,
) -> list[int]:
    """Allocate at least one item per order, with no more than five per order."""
    counts = [1] * order_count
    for _ in range(item_count - order_count):
        eligible = [i for i, value in enumerate(counts) if value < min(product_count, 5)]
        if not eligible:
            raise ValueError("Unable to allocate requested order items")
        counts[rng.choice(eligible)] += 1
    return counts


def assign_order_statuses(
    order_ids: list[str],
    shipment_count: int,
    rng: random.Random,
) -> dict[str, str]:
    """Create a coherent small order lifecycle population."""
    shuffled = order_ids[:]
    rng.shuffle(shuffled)

    delivered_count = round(shipment_count * 0.70)
    statuses: dict[str, str] = {}

    for order_id in shuffled[:delivered_count]:
        statuses[order_id] = "DELIVERED"
    for order_id in shuffled[delivered_count:shipment_count]:
        statuses[order_id] = "SHIPPED"

    remaining = shuffled[shipment_count:]
    rng.shuffle(remaining)
    paid_count = round(len(remaining) * 0.60)
    cancelled_count = round(len(remaining) * 0.20)

    for order_id in remaining[:paid_count]:
        statuses[order_id] = "PAID"
    for order_id in remaining[paid_count:paid_count + cancelled_count]:
        statuses[order_id] = "CANCELLED"
    for order_id in remaining[paid_count + cancelled_count:]:
        statuses[order_id] = "CREATED"

    return statuses


def build_dataset(
    *,
    seed: int = 42,
    customers_count: int = 80,
    products_count: int = 40,
    orders_count: int = 200,
    order_items_count: int = 300,
    shipments_count: int = 150,
) -> dict[str, list[dict[str, Any]]]:
    """Build all relational batch entities and a separate order-event stream."""
    validate_parameters(
        customers_count, products_count, orders_count,
        order_items_count, shipments_count,
    )
    rng = random.Random(seed)

    customers = generate_customers(customers_count, rng)
    products = generate_products(products_count, rng)
    customer_ids = [row["customer_id"] for row in customers]
    order_ids = [f"O{index:06d}" for index in range(1, orders_count + 1)]
    status_by_order = assign_order_statuses(order_ids, shipments_count, rng)
    item_allocations = allocate_order_items(
        orders_count, order_items_count, products_count, rng,
    )

    orders: list[dict[str, Any]] = []
    order_items: list[dict[str, Any]] = []
    payments: list[dict[str, Any]] = []
    shipments: list[dict[str, Any]] = []
    events: list[dict[str, Any]] = []
    order_context: dict[str, dict[str, Any]] = {}

    for index, order_id in enumerate(order_ids):
        created_at = random_timestamp(rng, BASE_TIME, 60)
        status = status_by_order[order_id]
        selected_customer = rng.choice(customer_ids)
        selected_products = rng.sample(products, item_allocations[index])

        gross_total = Decimal("0.00")
        discount_total = Decimal("0.00")

        for line_number, product in enumerate(selected_products, start=1):
            quantity = rng.randint(1, 3)
            unit_price = Decimal(product["unit_price"])
            line_gross = unit_price * quantity
            discount_rate = rng.choice([
                Decimal("0.00"), Decimal("0.05"),
                Decimal("0.10"), Decimal("0.15"),
            ])
            line_discount = (line_gross * discount_rate).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP,
            )
            line_net = line_gross - line_discount
            gross_total += line_gross
            discount_total += line_discount

            order_items.append({
                "order_id": order_id,
                "order_line_id": line_number,
                "product_id": product["product_id"],
                "quantity": quantity,
                "unit_price": money(unit_price),
                "line_gross_amount": money(line_gross),
                "line_discount_amount": money(line_discount),
                "line_net_amount": money(line_net),
            })

        shipping_amount = Decimal("0.00") if status == "CANCELLED" else Decimal(rng.choice([0, 990, 1490, 1990])) / 100
        taxable_amount = gross_total - discount_total
        tax_amount = (taxable_amount * Decimal("0.08")).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP,
        )
        order_total = taxable_amount + shipping_amount + tax_amount

        payment_created_at = created_at + timedelta(minutes=rng.randint(1, 90))
        if status in {"PAID", "SHIPPED", "DELIVERED"}:
            payment_status = "CAPTURED"
            payment_resolved_at = payment_created_at + timedelta(minutes=rng.randint(1, 5))
        elif status == "CANCELLED":
            payment_status = "VOIDED"
            payment_resolved_at = payment_created_at + timedelta(minutes=rng.randint(1, 5))
        else:
            payment_status = "PENDING"
            payment_resolved_at = None

        payment_id = f"PM{index + 1:06d}"
        payment = {
            "payment_id": payment_id,
            "order_id": order_id,
            "payment_created_at": iso_utc(payment_created_at),
            "payment_resolved_at": iso_utc(payment_resolved_at),
            "payment_method": rng.choice(PAYMENT_METHODS),
            "payment_status": payment_status,
            "amount": money(order_total),
            "currency_code": "BRL",
        }
        payments.append(payment)

        order = {
            "order_id": order_id,
            "customer_id": selected_customer,
            "order_created_at": iso_utc(created_at),
            "order_status": status,
            "sales_channel": rng.choice(SALES_CHANNELS),
            "currency_code": "BRL",
            "merchandise_gross_amount": money(gross_total),
            "discount_amount": money(discount_total),
            "shipping_amount": money(shipping_amount),
            "tax_amount": money(tax_amount),
            "order_total_amount": money(order_total),
            "updated_at": iso_utc(payment_resolved_at or created_at),
        }
        orders.append(order)
        order_context[order_id] = {
            "created_at": created_at,
            "status": status,
            "payment": payment,
            "order": order,
        }

    shipment_index = 0
    for order_id in order_ids:
        context = order_context[order_id]
        status = context["status"]
        if status not in {"SHIPPED", "DELIVERED"}:
            continue

        shipment_index += 1
        shipped_at = context["created_at"] + timedelta(days=rng.randint(1, 4))
        delivered_at = (
            shipped_at + timedelta(days=rng.randint(1, 6))
            if status == "DELIVERED" else None
        )
        updated_at = delivered_at or shipped_at
        shipment = {
            "shipment_id": f"SH{shipment_index:06d}",
            "order_id": order_id,
            "carrier_code": rng.choice(CARRIERS),
            "shipped_at": iso_utc(shipped_at),
            "delivered_at": iso_utc(delivered_at),
            "shipment_status": "DELIVERED" if delivered_at else "IN_TRANSIT",
            "updated_at": iso_utc(updated_at),
        }
        shipments.append(shipment)
        context["shipment"] = shipment
        context["order"]["updated_at"] = iso_utc(updated_at)

    def add_event(
        event_id: int,
        event_type: str,
        order_id: str,
        event_time: datetime,
        producer: str,
        payload: dict[str, Any],
    ) -> dict[str, Any]:
        return {
            "event_id": f"EV{event_id:07d}",
            "event_type": event_type,
            "event_version": 1,
            "order_id": order_id,
            "event_time": iso_utc(event_time),
            "producer_time": iso_utc(event_time + timedelta(seconds=rng.randint(1, 8))),
            "producer": producer,
            "payload": payload,
        }

    event_number = 0
    for order_id in order_ids:
        context = order_context[order_id]
        order = context["order"]
        status = context["status"]
        created_at = context["created_at"]
        payment = context["payment"]
        shipment = context.get("shipment")

        event_number += 1
        events.append(add_event(
            event_number, "order.created", order_id, created_at,
            "checkout-service", {
                "customer_id": order["customer_id"],
                "sales_channel": order["sales_channel"],
                "currency_code": order["currency_code"],
                "order_total_amount": order["order_total_amount"],
            },
        ))

        if payment["payment_status"] == "CAPTURED":
            event_number += 1
            captured_at = datetime.fromisoformat(
                payment["payment_resolved_at"].replace("Z", "+00:00"),
            )
            events.append(add_event(
                event_number, "payment.captured", order_id, captured_at,
                "payment-service", {
                    "payment_id": payment["payment_id"],
                    "amount": payment["amount"],
                    "currency_code": payment["currency_code"],
                    "payment_method": payment["payment_method"],
                },
            ))

        if shipment:
            shipped_at = datetime.fromisoformat(shipment["shipped_at"].replace("Z", "+00:00"))
            event_number += 1
            events.append(add_event(
                event_number, "order.shipped", order_id, shipped_at,
                "fulfillment-service", {
                    "shipment_id": shipment["shipment_id"],
                    "carrier_code": shipment["carrier_code"],
                },
            ))
            if shipment["delivered_at"]:
                delivered_at = datetime.fromisoformat(
                    shipment["delivered_at"].replace("Z", "+00:00"),
                )
                event_number += 1
                events.append(add_event(
                    event_number, "order.delivered", order_id, delivered_at,
                    "fulfillment-service", {
                        "shipment_id": shipment["shipment_id"],
                        "carrier_code": shipment["carrier_code"],
                    },
                ))

        if status == "CANCELLED":
            cancelled_at = created_at + timedelta(hours=rng.randint(1, 48))
            event_number += 1
            events.append(add_event(
                event_number, "order.cancelled", order_id, cancelled_at,
                "order-management-service", {
                    "reason_code": rng.choice(["CUSTOMER_REQUEST", "PAYMENT_TIMEOUT"]),
                },
            ))

    events.sort(key=lambda row: (row["event_time"], row["event_id"]))

    return {
        "customers": customers,
        "products": products,
        "orders": orders,
        "order_items": order_items,
        "payments": payments,
        "shipments": shipments,
        "events": events,
    }


def write_dataset(
    dataset: dict[str, list[dict[str, Any]]],
    output_dir: str | Path,
    seed: int,
) -> dict[str, Any]:
    """Write batch entities as CSV and streaming events as JSON Lines."""
    output_path = Path(output_dir)
    batch_path = output_path / "batch"
    streaming_path = output_path / "streaming"
    batch_path.mkdir(parents=True, exist_ok=True)
    streaming_path.mkdir(parents=True, exist_ok=True)

    counts: dict[str, int] = {}
    for entity, fieldnames in CSV_FIELDS.items():
        rows = dataset[entity]
        target = batch_path / f"{entity}.csv"
        with target.open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        counts[entity] = len(rows)

    events_path = streaming_path / "order_events.jsonl"
    with events_path.open("w", encoding="utf-8", newline="\n") as file:
        for event in dataset["events"]:
            file.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
    counts["events"] = len(dataset["events"])

    batch_total = sum(counts[name] for name in CSV_FIELDS)
    manifest = {
        "generator_version": GENERATOR_VERSION,
        "seed": seed,
        "reference_start": iso_utc(BASE_TIME),
        "currency_code": "BRL",
        "record_counts": counts,
        "batch_record_total": batch_total,
        "streaming_event_total": counts["events"],
        "total_records_including_events": batch_total + counts["events"],
    }
    metadata_path = output_path / "manifest.json"
    metadata_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return manifest


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a small synthetic e-commerce dataset for Azure/AWS data platform labs.",
    )
    parser.add_argument("--output-dir", default="output", help="Output directory (default: ./output)")
    parser.add_argument("--seed", type=int, default=42, help="Random seed (default: 42)")
    parser.add_argument("--customers", type=int, default=80, help="Number of customers (default: 80)")
    parser.add_argument("--products", type=int, default=40, help="Number of products (default: 40)")
    parser.add_argument("--orders", type=int, default=200, help="Number of orders (default: 200)")
    parser.add_argument("--order-items", type=int, default=300, help="Number of order lines (default: 300)")
    parser.add_argument("--shipments", type=int, default=150, help="Number of shipped orders (default: 150)")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        dataset = build_dataset(
            seed=args.seed,
            customers_count=args.customers,
            products_count=args.products,
            orders_count=args.orders,
            order_items_count=args.order_items,
            shipments_count=args.shipments,
        )
    except ValueError as exc:
        raise SystemExit(f"Invalid generator parameters: {exc}") from exc

    manifest = write_dataset(dataset, args.output_dir, args.seed)
    print(json.dumps(manifest, indent=2, ensure_ascii=False))
    print(f"\nDataset written to: {Path(args.output_dir).resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
