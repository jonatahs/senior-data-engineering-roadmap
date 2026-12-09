import csv
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

CONTRACT_DIR = Path(__file__).resolve().parents[1]
REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(CONTRACT_DIR))

from validate_dataset import validate_dataset  # noqa: E402

SAMPLE_DATA = REPOSITORY_ROOT / "shared" / "data-generator" / "sample-data"


class SharedDataContractTests(unittest.TestCase):
    def _copy_sample(self, target: Path) -> Path:
        destination = target / "sample-data"
        shutil.copytree(SAMPLE_DATA, destination)
        return destination

    def test_committed_sample_dataset_passes_contract(self):
        self.assertEqual(validate_dataset(SAMPLE_DATA), [])

    def test_duplicate_customer_key_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = self._copy_sample(Path(temporary))
            path = root / "batch" / "customers.csv"
            with path.open("r", encoding="utf-8", newline="") as source:
                rows = list(csv.DictReader(source))
                headers = list(rows[0])
            rows.append(rows[0].copy())
            with path.open("w", encoding="utf-8", newline="") as target:
                writer = csv.DictWriter(target, fieldnames=headers)
                writer.writeheader()
                writer.writerows(rows)
            issues = validate_dataset(root)
            self.assertTrue(any("customers: duplicate primary key" in issue for issue in issues))

    def test_orphan_customer_reference_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = self._copy_sample(Path(temporary))
            path = root / "batch" / "orders.csv"
            with path.open("r", encoding="utf-8", newline="") as source:
                rows = list(csv.DictReader(source))
                headers = list(rows[0])
            rows[0]["customer_id"] = "C99999"
            with path.open("w", encoding="utf-8", newline="") as target:
                writer = csv.DictWriter(target, fieldnames=headers)
                writer.writeheader()
                writer.writerows(rows)
            issues = validate_dataset(root)
            self.assertTrue(any("customer_id 'C99999' does not exist" in issue for issue in issues))

    def test_order_total_reconciliation_is_enforced(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = self._copy_sample(Path(temporary))
            path = root / "batch" / "orders.csv"
            with path.open("r", encoding="utf-8", newline="") as source:
                rows = list(csv.DictReader(source))
                headers = list(rows[0])
            rows[0]["order_total_amount"] = "0.00"
            with path.open("w", encoding="utf-8", newline="") as target:
                writer = csv.DictWriter(target, fieldnames=headers)
                writer.writeheader()
                writer.writerows(rows)
            issues = validate_dataset(root)
            self.assertTrue(any("order_total_amount does not reconcile" in issue for issue in issues))


if __name__ == "__main__":
    unittest.main()
