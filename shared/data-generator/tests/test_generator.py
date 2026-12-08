import csv
import json
import tempfile
import unittest
from pathlib import Path

from generator import build_dataset, write_dataset


class ECommerceGeneratorTests(unittest.TestCase):
    def test_default_batch_counts_are_approximately_one_thousand(self):
        dataset = build_dataset()
        batch_total = sum(
            len(dataset[name])
            for name in ("customers", "products", "orders", "order_items", "payments", "shipments")
        )
        self.assertEqual(batch_total, 970)
        self.assertEqual(len(dataset["customers"]), 80)
        self.assertEqual(len(dataset["products"]), 40)
        self.assertEqual(len(dataset["orders"]), 200)
        self.assertEqual(len(dataset["order_items"]), 300)
        self.assertEqual(len(dataset["payments"]), 200)
        self.assertEqual(len(dataset["shipments"]), 150)
        self.assertEqual(len(dataset["events"]), 645)

    def test_dataset_is_reproducible_with_same_seed(self):
        first = build_dataset(seed=123)
        second = build_dataset(seed=123)
        self.assertEqual(first, second)

    def test_different_seeds_produce_different_records(self):
        first = build_dataset(seed=123)
        second = build_dataset(seed=456)
        self.assertNotEqual(first["orders"], second["orders"])

    def test_referential_integrity(self):
        dataset = build_dataset()
        customer_ids = {row["customer_id"] for row in dataset["customers"]}
        product_ids = {row["product_id"] for row in dataset["products"]}
        order_ids = {row["order_id"] for row in dataset["orders"]}

        self.assertTrue(all(row["customer_id"] in customer_ids for row in dataset["orders"]))
        self.assertTrue(all(row["order_id"] in order_ids for row in dataset["order_items"]))
        self.assertTrue(all(row["product_id"] in product_ids for row in dataset["order_items"]))
        self.assertTrue(all(row["order_id"] in order_ids for row in dataset["payments"]))
        self.assertTrue(all(row["order_id"] in order_ids for row in dataset["shipments"]))
        self.assertTrue(all(row["order_id"] in order_ids for row in dataset["events"]))

    def test_unique_keys(self):
        dataset = build_dataset()
        for entity, key in (
            ("customers", "customer_id"),
            ("products", "product_id"),
            ("orders", "order_id"),
            ("payments", "payment_id"),
            ("shipments", "shipment_id"),
            ("events", "event_id"),
        ):
            values = [row[key] for row in dataset[entity]]
            self.assertEqual(len(values), len(set(values)), entity)

    def test_every_order_has_at_least_one_item(self):
        dataset = build_dataset()
        item_counts = {}
        for row in dataset["order_items"]:
            item_counts[row["order_id"]] = item_counts.get(row["order_id"], 0) + 1
        self.assertEqual(set(item_counts), {row["order_id"] for row in dataset["orders"]})
        self.assertTrue(all(count >= 1 for count in item_counts.values()))

    def test_streaming_events_are_sorted_by_event_time(self):
        dataset = build_dataset()
        timestamps = [event["event_time"] for event in dataset["events"]]
        self.assertEqual(timestamps, sorted(timestamps))

    def test_output_files_and_manifest(self):
        dataset = build_dataset()
        with tempfile.TemporaryDirectory() as temp_dir:
            manifest = write_dataset(dataset, temp_dir, seed=42)
            root = Path(temp_dir)

            self.assertTrue((root / "batch" / "orders.csv").exists())
            self.assertTrue((root / "streaming" / "order_events.jsonl").exists())
            self.assertTrue((root / "manifest.json").exists())

            with (root / "batch" / "orders.csv").open(encoding="utf-8", newline="") as file:
                rows = list(csv.DictReader(file))
            self.assertEqual(len(rows), 200)

            with (root / "streaming" / "order_events.jsonl").open(encoding="utf-8") as file:
                events = [json.loads(line) for line in file if line.strip()]
            self.assertEqual(len(events), 645)
            self.assertEqual(manifest["batch_record_total"], 970)
            self.assertEqual(manifest["streaming_event_total"], 645)

    def test_invalid_order_item_count_is_rejected(self):
        with self.assertRaises(ValueError):
            build_dataset(orders_count=10, order_items_count=9)

    def test_shipment_count_cannot_exceed_order_count(self):
        with self.assertRaises(ValueError):
            build_dataset(orders_count=10, order_items_count=10, shipments_count=11)


if __name__ == "__main__":
    unittest.main()
