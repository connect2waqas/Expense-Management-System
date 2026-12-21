
import json
import tempfile
import unittest

from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

from expense_tracker.models.transaction import Transaction
from expense_tracker.storage.transaction_storage import (
    transaction_to_dict,
    dict_to_transaction,
    load_transactions,
    save_transactions
)
class TestTransactionStorage(unittest.TestCase):

    # Tests for transaction_to_dict()

    def test_transaction_to_dict_returns_dictionary(self):
        transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("1500.00"),
            category="Food",
            date="2026-12-21",
            description="Lunch"
        )

        data = transaction_to_dict(transaction)

        self.assertIsInstance(data, dict)

    def test_transaction_to_dict_converts_amount_to_string(self):
        transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("1500.50"),
            category="Food",
            date="2026-12-21",
            description="Lunch"
        )

        data = transaction_to_dict(transaction)

        self.assertEqual(data["amount"], "1500.50")
        self.assertIsInstance(data["amount"], str)

    def test_transaction_to_dict_converts_all_fields(self):
        transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("1500.00"),
            category="Food",
            date="2026-12-21",
            description="Lunch"
        )

        expected_data = {
            "transaction_id": 1,
            "transaction_type": "expense",
            "amount": "1500.00",
            "category": "Food",
            "date": "2026-12-21",
            "description": "Lunch"
        }

        data = transaction_to_dict(transaction)

        self.assertEqual(data, expected_data)

    # Tests for dict_to_transaction()

    def test_dict_to_transaction_returns_transaction_object(self):
        data = {
            "transaction_id": 1,
            "transaction_type": "expense",
            "amount": "1500.00",
            "category": "Food",
            "date": "2026-12-21",
            "description": "Lunch"
        }

        transaction = dict_to_transaction(data)

        self.assertIsInstance(transaction, Transaction)

    def test_dict_to_transaction_converts_amount_to_decimal(self):
        data = {
            "transaction_id": 1,
            "transaction_type": "expense",
            "amount": "1500.50",
            "category": "Food",
            "date": "2026-12-21",
            "description": "Lunch"
        }

        transaction = dict_to_transaction(data)

        self.assertEqual(transaction.amount, Decimal("1500.50"))
        self.assertIsInstance(transaction.amount, Decimal)

    # Tests for load_transactions()

    def test_load_returns_empty_list_when_file_is_missing(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"

            with patch(
                "expense_tracker.storage.transaction_storage.get_transaction_file",
                return_value=file_path
            ):
                transactions = load_transactions()

            self.assertEqual(transactions, [])
            self.assertTrue(file_path.exists())

    def test_load_returns_multiple_transaction_objects(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"

            data = [
                {
                    "transaction_id": 1,
                    "transaction_type": "expense",
                    "amount": "1500.00",
                    "category": "Food",
                    "date": "2026-12-21",
                    "description": "Lunch"
                },
                {
                    "transaction_id": 2,
                    "transaction_type": "income",
                    "amount": "5000.00",
                    "category": "Freelancing",
                    "date": "2026-12-21",
                    "description": "Python project"
                }
            ]

            file_path.write_text(json.dumps(data), encoding="utf-8")

            with patch(
                "expense_tracker.storage.transaction_storage.get_transaction_file",
                return_value=file_path
            ):
                transactions = load_transactions()

            self.assertEqual(len(transactions), 2)
            self.assertIsInstance(transactions[0], Transaction)
            self.assertIsInstance(transactions[1], Transaction)
            self.assertEqual(transactions[0].amount, Decimal("1500.00"))
            self.assertEqual(transactions[1].amount, Decimal("5000.00"))

    def test_load_rejects_invalid_transaction_data(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"

            data = [
                {
                    "transaction_id": 1,
                    "transaction_type": "expense",
                    "amount": "0.00",
                    "category": "Food",
                    "date": "2026-12-21",
                    "description": "Lunch"
                }
            ]

            file_path.write_text(json.dumps(data), encoding="utf-8")

            with patch(
                "expense_tracker.storage.transaction_storage.get_transaction_file",
                return_value=file_path
            ):
                with self.assertRaises(ValueError):
                    load_transactions()

    # Tests for save_transactions()

    def test_save_creates_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"

            with patch(
                "expense_tracker.storage.transaction_storage.get_transaction_file",
                return_value=file_path
            ):
                save_transactions([])

            self.assertTrue(file_path.exists())

    def test_save_writes_multiple_transactions(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"

            transactions = [
                Transaction(
                    transaction_id=1,
                    transaction_type="expense",
                    amount=Decimal("1500.00"),
                    category="Food",
                    date="2026-12-21",
                    description="Lunch"
                ),
                Transaction(
                    transaction_id=2,
                    transaction_type="income",
                    amount=Decimal("5000.00"),
                    category="Freelancing",
                    date="2026-12-21",
                    description="Python project"
                )
            ]
            with patch(
                "expense_tracker.storage.transaction_storage.get_transaction_file",
                return_value=file_path
            ):
                save_transactions(transactions)

            with file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            self.assertEqual(len(data), 2)
            self.assertEqual(data[0]["amount"], "1500.00")
            self.assertEqual(data[1]["amount"], "5000.00")

    def test_save_and_load_preserve_transactions(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.json"

            transactions = [
                Transaction(
                    transaction_id=1,
                    transaction_type="expense",
                    amount=Decimal("1500.50"),
                    category="Food",
                    date="2026-12-21",
                    description="Lunch"
                )
            ]
            with patch(
                "expense_tracker.storage.transaction_storage.get_transaction_file",
                return_value=file_path
            ):
                save_transactions(transactions)
                loaded_transactions = load_transactions()

            self.assertEqual(loaded_transactions, transactions)

if __name__ == "__main__":
    unittest.main()
