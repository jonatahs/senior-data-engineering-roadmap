#!/usr/bin/env python3
"""Validate the shared synthetic e-commerce dataset against contract v1.0.0."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
CONTRACT_PATH = HERE / "contracts" / "ecommerce-source-contract.v1.json"
DEFAULT_DATASET_DIR = HERE.parent / "data-generator" / "sample-data"
BATCH_ENTITIES = ("customers", "products", "orders", "order_items", "payments", "shipments")


def _timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None or not value.endswith("Z"):
        return None
    return parsed


def _decimal(value: Any) -> Decimal | None:
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None
    return result if result.is_finite() else None


def _validate_value(value: Any, spec: dict[str, Any], location: str, issues: list[str]) -> None:
    if value is None or value == "":
        if spec.get("nullable", False):
            return
        issues.append(f"{location}: value is required")
        return

    value_type = spec["type"]
    if value_type == "string":
        if not isinstance(value, str):
            issues.append(f"{location}: expected string")
            return
        if spec.get("pattern") and re.fullmatch(spec["pattern"], value) is None:
            issues.append(f"{location}: value does not match pattern {spec['pattern']}")
        if spec.get("enum") and value not in spec["enum"]:
            issues.append(f"{location}: value {value!r} is not in allowed set {spec['enum']}")
    elif value_type == "decimal":
        number = _decimal(value)
        if number is None:
            issues.append(f"{location}: expected a finite decimal number")
            return
        if "minimum" in spec and number < Decimal(str(spec["minimum"])):
            issues.append(f"{location}: value must be >= {spec['minimum']}")
        if "scale" in spec and number.as_tuple().exponent < -int(spec["scale"]):
            issues.append(f"{location}: value has more than {spec['scale']} decimal places")
    elif value_type == "integer":
        if isinstance(value, bool):
            issues.append(f"{location}: expected integer")
            return
        try:
            number = int(value)
        except (ValueError, TypeError):
            issues.append(f"{location}: expected integer")
            return
        if str(number) != str(value):
            issues.append(f"{location}: expected integer without decimal notation")
        if "minimum" in spec and number < int(spec["minimum"]):
            issues.append(f"{location}: value must be >= {spec['minimum']}")
    elif value_type == "boolean":
        if value not in ("True", "False", True, False):
            issues.append(f"{location}: expected True or False")
    elif value_type == "timestamp":
        if _timestamp(value) is None:
            issues.append(f"{location}: expected ISO 8601 UTC timestamp ending in Z")
    elif value_type == "object":
        if not isinstance(value, dict):
            issues.append(f"{location}: expected JSON object")
    else:
        issues.append(f"{location}: unsupported contract type {value_type!r}")


def _read_csv_entity(dataset_dir: Path, entity: str, entity_contract: dict[str, Any], issues: list[str]) -> list[dict[str, str]]:
    path = dataset_dir / entity_contract["file"]
    if not path.is_file():
        issues.append(f"{entity}: missing file {path}")
        return []
    expected_fields = list(entity_contract["fields"])
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as source:
            reader = csv.DictReader(source)
            actual_fields = reader.fieldnames or []
            if actual_fields != expected_fields:
                issues.append(f"{entity}: header mismatch; expected {expected_fields}, received {actual_fields}")
            rows: list[dict[str, str]] = []
            for row_number, row in enumerate(reader, start=2):
                if None in row:
                    issues.append(f"{entity} row {row_number}: contains more values than the header")
                record = {key: value for key, value in row.items() if key is not None}
                for field_name, field_spec in entity_contract["fields"].items():
                    _validate_value(record.get(field_name), field_spec, f"{entity} row {row_number}.{field_name}", issues)
                rows.append(record)
            return rows
    except (OSError, UnicodeError, csv.Error) as exc:
        issues.append(f"{entity}: could not read CSV: {exc}")
        return []


def _read_events(dataset_dir: Path, event_contract: dict[str, Any], issues: list[str]) -> list[dict[str, Any]]:
    path = dataset_dir / event_contract["file"]
    if not path.is_file():
        issues.append(f"order_events: missing file {path}")
        return []
    records: list[dict[str, Any]] = []
    expected_fields = set(event_contract["fields"])
    try:
        with path.open("r", encoding="utf-8") as source:
            for line_number, line in enumerate(source, start=1):
                if not line.strip():
                    issues.append(f"order_events line {line_number}: blank lines are not allowed")
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as exc:
                    issues.append(f"order_events line {line_number}: invalid JSON: {exc.msg}")
                    continue
                if not isinstance(record, dict):
                    issues.append(f"order_events line {line_number}: each JSONL record must be an object")
                    continue
                actual_fields = set(record)
                if actual_fields != expected_fields:
                    issues.append(f"order_events line {line_number}: field mismatch; missing={sorted(expected_fields - actual_fields)}, unexpected={sorted(actual_fields - expected_fields)}")
                for field_name, field_spec in event_contract["fields"].items():
                    _validate_value(record.get(field_name), field_spec, f"order_events line {line_number}.{field_name}", issues)
                event_type = record.get("event_type")
                payload_contract = event_contract["payloads"].get(event_type)
                payload = record.get("payload")
                if payload_contract and isinstance(payload, dict):
                    required = set(payload_contract["required"])
                    allowed = set(payload_contract["fields"])
                    actual = set(payload)
                    if not required.issubset(actual):
                        issues.append(f"order_events line {line_number}.payload: missing {sorted(required - actual)}")
                    if actual - allowed:
                        issues.append(f"order_events line {line_number}.payload: unexpected {sorted(actual - allowed)}")
                    for name, spec in payload_contract["fields"].items():
                        _validate_value(payload.get(name), spec, f"order_events line {line_number}.payload.{name}", issues)
                records.append(record)
        return records
    except (OSError, UnicodeError) as exc:
        issues.append(f"order_events: could not read JSONL: {exc}")
        return []


def _check_unique(rows: list[dict[str, Any]], key_fields: list[str], label: str, issues: list[str]) -> None:
    seen: set[tuple[Any, ...]] = set()
    for row in rows:
        key = tuple(row.get(name) for name in key_fields)
        if any(value in (None, "") for value in key):
            continue
        if key in seen:
            issues.append(f"{label}: duplicate primary key {key}")
        seen.add(key)


def _check_manifest(dataset_dir: Path, batch_rows: dict[str, list[dict[str, str]]], events: list[dict[str, Any]], contract: dict[str, Any], issues: list[str]) -> None:
    path = dataset_dir / "manifest.json"
    if not path.is_file():
        issues.append(f"manifest: missing file {path}")
        return
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        issues.append(f"manifest: could not read JSON: {exc}")
        return
    if not isinstance(manifest, dict):
        issues.append("manifest: root must be a JSON object")
        return
    missing = set(contract["manifest"]["required_fields"]) - set(manifest)
    if missing:
        issues.append(f"manifest: missing fields {sorted(missing)}")
        return
    if manifest.get("generator_version") not in contract["compatible_generator_versions"]:
        issues.append(f"manifest: generator version {manifest.get('generator_version')!r} is not compatible with contract {contract['contract_version']}")
    if manifest.get("currency_code") != contract["currency_code"]:
        issues.append(f"manifest: expected currency {contract['currency_code']}, got {manifest.get('currency_code')!r}")
    record_counts = manifest.get("record_counts", {})
    if not isinstance(record_counts, dict):
        issues.append("manifest: record_counts must be a JSON object")
        return
    for entity, rows in batch_rows.items():
        if record_counts.get(entity) != len(rows):
            issues.append(f"manifest: {entity} count is {record_counts.get(entity)!r}, actual count is {len(rows)}")
    if record_counts.get("events") != len(events):
        issues.append(f"manifest: events count is {record_counts.get('events')!r}, actual count is {len(events)}")
    batch_total = sum(len(rows) for rows in batch_rows.values())
    if manifest.get("batch_record_total") != batch_total:
        issues.append(f"manifest: batch_record_total is {manifest.get('batch_record_total')!r}, actual is {batch_total}")
    if manifest.get("streaming_event_total") != len(events):
        issues.append(f"manifest: streaming_event_total is {manifest.get('streaming_event_total')!r}, actual is {len(events)}")
    if manifest.get("total_records_including_events") != batch_total + len(events):
        issues.append("manifest: total_records_including_events does not equal batch plus streaming records")


def _safe_int(value: Any) -> int | None:
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


def _check_relationships(batch_rows: dict[str, list[dict[str, str]]], events: list[dict[str, Any]], issues: list[str]) -> None:
    customers = {row.get("customer_id") for row in batch_rows["customers"]}
    products = {row.get("product_id") for row in batch_rows["products"]}
    orders = {row.get("order_id"): row for row in batch_rows["orders"]}
    payments_by_order: dict[str, list[dict[str, str]]] = defaultdict(list)
    payments_by_id: dict[str, dict[str, str]] = {}
    shipments_by_order: dict[str, list[dict[str, str]]] = defaultdict(list)
    shipments_by_id: dict[str, dict[str, str]] = {}
    items_by_order: dict[str, list[dict[str, str]]] = defaultdict(list)

    for row in batch_rows["orders"]:
        if row.get("customer_id") not in customers:
            issues.append(f"orders: customer_id {row.get('customer_id')!r} does not exist")
    for row in batch_rows["order_items"]:
        if row.get("order_id") not in orders:
            issues.append(f"order_items: order_id {row.get('order_id')!r} does not exist")
        if row.get("product_id") not in products:
            issues.append(f"order_items: product_id {row.get('product_id')!r} does not exist")
        items_by_order[row.get("order_id", "")].append(row)
    for row in batch_rows["payments"]:
        order_id = row.get("order_id", "")
        if order_id not in orders:
            issues.append(f"payments: order_id {order_id!r} does not exist")
        payments_by_order[order_id].append(row)
        payments_by_id[row.get("payment_id")] = row
    for row in batch_rows["shipments"]:
        order_id = row.get("order_id", "")
        if order_id not in orders:
            issues.append(f"shipments: order_id {order_id!r} does not exist")
        shipments_by_order[order_id].append(row)
        shipments_by_id[row.get("shipment_id")] = row

    for order_id, order in orders.items():
        items = items_by_order.get(order_id, [])
        if not items:
            issues.append(f"orders {order_id}: at least one order item is required")
        line_numbers = [row.get("order_line_id") for row in items]
        if len(line_numbers) != len(set(line_numbers)):
            issues.append(f"orders {order_id}: order_line_id values must be unique")
        line_gross_total = Decimal("0.00")
        line_discount_total = Decimal("0.00")
        for item in items:
            unit_price = _decimal(item.get("unit_price"))
            quantity = _safe_int(item.get("quantity"))
            line_gross = _decimal(item.get("line_gross_amount"))
            line_discount = _decimal(item.get("line_discount_amount"))
            line_net = _decimal(item.get("line_net_amount"))
            if None not in (unit_price, quantity, line_gross) and unit_price * quantity != line_gross:
                issues.append(f"order_items {order_id}: line_gross_amount does not equal unit_price * quantity")
            if None not in (line_gross, line_discount, line_net):
                if line_gross - line_discount != line_net:
                    issues.append(f"order_items {order_id}: line_net_amount does not reconcile")
                line_gross_total += line_gross
                line_discount_total += line_discount

        merchandise_gross = _decimal(order.get("merchandise_gross_amount"))
        discount = _decimal(order.get("discount_amount"))
        shipping = _decimal(order.get("shipping_amount"))
        tax = _decimal(order.get("tax_amount"))
        order_total = _decimal(order.get("order_total_amount"))
        if None not in (merchandise_gross, discount, shipping, tax, order_total):
            if line_gross_total != merchandise_gross:
                issues.append(f"orders {order_id}: merchandise_gross_amount does not match order items")
            if line_discount_total != discount:
                issues.append(f"orders {order_id}: discount_amount does not match order items")
            if merchandise_gross - discount + shipping + tax != order_total:
                issues.append(f"orders {order_id}: order_total_amount does not reconcile")

        payments = payments_by_order.get(order_id, [])
        if len(payments) != 1:
            issues.append(f"orders {order_id}: expected exactly one payment in source contract v1.0.0")
        elif order_total is not None:
            payment_amount = _decimal(payments[0].get("amount"))
            if payment_amount is not None and payment_amount != order_total:
                issues.append(f"orders {order_id}: payment amount does not match order total")
        expected_payment_status = {
            "CREATED":"PENDING","PAID":"CAPTURED","SHIPPED":"CAPTURED","DELIVERED":"CAPTURED","CANCELLED":"VOIDED"
        }.get(order.get("order_status"))
        if payments and payments[0].get("payment_status") != expected_payment_status:
            issues.append(f"orders {order_id}: payment status is inconsistent with order status")

        shipments = shipments_by_order.get(order_id, [])
        order_status = order.get("order_status")
        expects_shipment = order_status in {"SHIPPED","DELIVERED"}
        if len(shipments) != (1 if expects_shipment else 0):
            quantity_text = "one" if expects_shipment else "no"
            issues.append(f"orders {order_id}: expected {quantity_text} shipment for status {order_status}")
        if shipments:
            shipment = shipments[0]
            expected_shipment_status = "DELIVERED" if order_status == "DELIVERED" else "IN_TRANSIT"
            if shipment.get("shipment_status") != expected_shipment_status:
                issues.append(f"orders {order_id}: shipment status is inconsistent with order status")
            shipped_at = _timestamp(shipment.get("shipped_at"))
            delivered_at = _timestamp(shipment.get("delivered_at"))
            if delivered_at and shipped_at and delivered_at < shipped_at:
                issues.append(f"shipments {shipment.get('shipment_id')}: delivered_at precedes shipped_at")
            if order_status == "DELIVERED" and delivered_at is None:
                issues.append(f"shipments {shipment.get('shipment_id')}: delivered_at is required for delivered orders")
            if order_status == "SHIPPED" and delivered_at is not None:
                issues.append(f"shipments {shipment.get('shipment_id')}: delivered_at must be empty for shipped orders")

    event_counts: dict[tuple[str, str], int] = defaultdict(int)
    prior_sort_key: tuple[str, str] | None = None
    for event in events:
        order_id = event.get("order_id", "")
        event_type = event.get("event_type", "")
        event_counts[(order_id, event_type)] += 1
        if order_id not in orders:
            issues.append(f"order_events: order_id {order_id!r} does not exist")
        event_time = _timestamp(event.get("event_time"))
        producer_time = _timestamp(event.get("producer_time"))
        if event_time and producer_time and producer_time < event_time:
            issues.append(f"order_events {event.get('event_id')}: producer_time precedes event_time")
        sort_key = (str(event.get("event_time", "")), str(event.get("event_id", "")))
        if prior_sort_key is not None and sort_key < prior_sort_key:
            issues.append("order_events: JSONL records must be sorted by event_time, then event_id")
        prior_sort_key = sort_key
        order = orders.get(order_id)
        if not order:
            continue
        payload = event.get("payload")
        if not isinstance(payload, dict):
            payload = {}
        if event_type == "order.created":
            if payload.get("customer_id") != order.get("customer_id"):
                issues.append(f"order_events {event.get('event_id')}: customer_id differs from order")
            if payload.get("sales_channel") != order.get("sales_channel"):
                issues.append(f"order_events {event.get('event_id')}: sales_channel differs from order")
            if _decimal(payload.get("order_total_amount")) != _decimal(order.get("order_total_amount")):
                issues.append(f"order_events {event.get('event_id')}: order total differs from order")
            if event.get("event_time") != order.get("order_created_at"):
                issues.append(f"order_events {event.get('event_id')}: event_time differs from order_created_at")
        elif event_type == "payment.captured":
            payment = payments_by_id.get(payload.get("payment_id"))
            if not payment or payment.get("order_id") != order_id:
                issues.append(f"order_events {event.get('event_id')}: payment_id does not belong to order")
            elif _decimal(payload.get("amount")) != _decimal(payment.get("amount")):
                issues.append(f"order_events {event.get('event_id')}: amount differs from payment")
        elif event_type in {"order.shipped","order.delivered"}:
            shipment = shipments_by_id.get(payload.get("shipment_id"))
            if not shipment or shipment.get("order_id") != order_id:
                issues.append(f"order_events {event.get('event_id')}: shipment_id does not belong to order")
            elif payload.get("carrier_code") != shipment.get("carrier_code"):
                issues.append(f"order_events {event.get('event_id')}: carrier_code differs from shipment")

    for order_id, order in orders.items():
        expected_counts = {
            "order.created":1,
            "payment.captured":1 if order.get("order_status") in {"PAID","SHIPPED","DELIVERED"} else 0,
            "order.shipped":1 if order.get("order_status") in {"SHIPPED","DELIVERED"} else 0,
            "order.delivered":1 if order.get("order_status") == "DELIVERED" else 0,
            "order.cancelled":1 if order.get("order_status") == "CANCELLED" else 0
        }
        for event_type, expected_count in expected_counts.items():
            actual_count = event_counts.get((order_id,event_type),0)
            if actual_count != expected_count:
                issues.append(f"orders {order_id}: expected {expected_count} {event_type} event(s), got {actual_count}")


def validate_dataset(dataset_dir: str | Path) -> list[str]:
    """Return all contract and data-quality violations for a generated dataset."""
    root = Path(dataset_dir)
    issues: list[str] = []
    try:
        contract = json.loads(CONTRACT_PATH.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return [f"contract: could not load {CONTRACT_PATH}: {exc}"]
    batch_rows: dict[str, list[dict[str, str]]] = {}
    for entity in BATCH_ENTITIES:
        entity_contract = contract["batch"][entity]
        rows = _read_csv_entity(root, entity, entity_contract, issues)
        batch_rows[entity] = rows
        _check_unique(rows, entity_contract["primary_key"], entity, issues)
    event_contract = contract["streaming"]["order_events"]
    events = _read_events(root, event_contract, issues)
    _check_unique(events, event_contract["primary_key"], "order_events", issues)
    _check_manifest(root, batch_rows, events, contract, issues)
    _check_relationships(batch_rows, events, issues)
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the shared e-commerce sample dataset.")
    parser.add_argument("--dataset-dir",default=str(DEFAULT_DATASET_DIR),
        help=f"Dataset directory containing batch/, streaming/, and manifest.json (default: {DEFAULT_DATASET_DIR})")
    args = parser.parse_args()
    issues = validate_dataset(args.dataset_dir)
    if issues:
        print(f"FAIL: {len(issues)} data contract / quality issue(s) found.")
        for issue in issues:
            print(f" - {issue}")
        return 1
    manifest = json.loads((Path(args.dataset_dir) / "manifest.json").read_text(encoding="utf-8"))
    print(f"PASS: data contract v1.0.0 validated {manifest['batch_record_total']} batch records and {manifest['streaming_event_total']} streaming events.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
