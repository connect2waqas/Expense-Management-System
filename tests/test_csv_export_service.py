
import csv
import unittest

from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from expense_tracker.models.transaction import Transaction
from expense_tracker.services.csv_export_service import (
    export_transactions_to_csv
)


class TestCSVExportService(unittest.TestCase):

    # Tests for export_transactions_to_csv()

    def test_export_creates_csv_file(self):
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.csv"

            with patch(
                "expense_tracker.services.csv_export_service.load_transactions",
                return_value=[]
            ):
                result = export_transactions_to_csv(file_path)

            self.assertTrue(file_path.exists())
            self.assertEqual(result, file_path)
            self.assertIsInstance(result, Path)

    def test_export_writes_correct_csv_headers(self):
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.csv"

            with patch(
                "expense_tracker.services.csv_export_service.load_transactions",
                return_value=[]
            ):
                export_transactions_to_csv(file_path)

            with file_path.open("r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)

                expected_headers = [
                    "transaction_id",
                    "transaction_type",
                    "amount",
                    "category",
                    "date",
                    "description"
                ]

                self.assertEqual(reader.fieldnames, expected_headers)

    def test_export_writes_multiple_transactions(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("1500.00"),
                category="Food",
                date="2026-12-01",
                description="Lunch"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="income",
                amount=Decimal("50000.00"),
                category="Salary",
                date="2026-12-05",
                description="Monthly salary"
            )
        ]

        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.csv"

            with patch(
                "expense_tracker.services.csv_export_service.load_transactions",
                return_value=transactions
            ):
                export_transactions_to_csv(file_path)

            with file_path.open("r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)
                rows = list(reader)

            self.assertEqual(len(rows), 2)

            self.assertEqual(rows[0]["transaction_id"], "1")
            self.assertEqual(rows[0]["transaction_type"], "expense")
            self.assertEqual(rows[0]["category"], "Food")

            self.assertEqual(rows[1]["transaction_id"], "2")
            self.assertEqual(rows[1]["transaction_type"], "income")
            self.assertEqual(rows[1]["category"], "Salary")

    def test_export_preserves_decimal_amounts(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("1500.50"),
                category="Food",
                date="2026-12-01"
            )
        ]

        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.csv"

            with patch(
                "expense_tracker.services.csv_export_service.load_transactions",
                return_value=transactions
            ):
                export_transactions_to_csv(file_path)

            with file_path.open("r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)
                rows = list(reader)

            self.assertEqual(rows[0]["amount"], "1500.50")

    def test_export_preserves_transaction_dates(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-21",
                description="Dinner"
            )
        ]

        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.csv"

            with patch(
                "expense_tracker.services.csv_export_service.load_transactions",
                return_value=transactions
            ):
                export_transactions_to_csv(file_path)

            with file_path.open("r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)
                rows = list(reader)

            self.assertEqual(rows[0]["date"], "2026-12-21")
            self.assertEqual(rows[0]["description"], "Dinner")

    def test_export_preserves_empty_description(self):
        transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("500.00"),
            category="Food",
            date="2026-12-21",
            description=""
        )

        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.csv"

            with patch(
                "expense_tracker.services.csv_export_service.load_transactions",
                return_value=[transaction]
            ):
                export_transactions_to_csv(file_path)

            with file_path.open("r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)
                rows = list(reader)

            self.assertEqual(rows[0]["description"], "")

    def test_export_writes_headers_when_no_transactions_exist(self):
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.csv"

            with patch(
                "expense_tracker.services.csv_export_service.load_transactions",
                return_value=[]
            ):
                export_transactions_to_csv(file_path)

            with file_path.open("r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)
                rows = list(reader)

            self.assertEqual(len(rows), 0)

            self.assertEqual(
                reader.fieldnames,
                [
                    "transaction_id",
                    "transaction_type",
                    "amount",
                    "category",
                    "date",
                    "description"
                ]
            )

    def test_export_accepts_string_destination_path(self):
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.csv"

            with patch(
                "expense_tracker.services.csv_export_service.load_transactions",
                return_value=[]
            ):
                result = export_transactions_to_csv(str(file_path))

            self.assertTrue(file_path.exists())
            self.assertEqual(result, file_path)

    def test_export_rejects_invalid_destination_type(self):
        with self.assertRaises(TypeError):
            export_transactions_to_csv(123)

    def test_export_rejects_empty_destination_path(self):
        with self.assertRaises(ValueError):
            export_transactions_to_csv("   ")

    def test_export_raises_error_when_file_cannot_be_written(self):
        with patch(
            "expense_tracker.services.csv_export_service.load_transactions",
            return_value=[]
        ), patch(
            "expense_tracker.services.csv_export_service.Path.open",
            side_effect=PermissionError("Access denied")
        ):

            with self.assertRaisesRegex(
                OSError,
                "Failed to export transactions"
            ):
                export_transactions_to_csv(
                    "transactions.csv"
                )


if __name__ == "__main__":
    unittest.main()
