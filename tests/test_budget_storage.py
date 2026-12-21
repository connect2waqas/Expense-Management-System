import json
import tempfile
import unittest

from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

from expense_tracker.models.budget import Budget
from expense_tracker.storage.budget_storage import (
    budget_to_dict,
    dict_to_budget,
    load_budgets,
    save_budgets
)


class TestBudgetStorage(unittest.TestCase):

    # Tests for budget_to_dict()

    def test_budget_to_dict_returns_dictionary(self):
        budget = Budget(
            budget_id=1,
            budget_type="category",
            amount=Decimal("10000.00"),
            month=12,
            year=2026,
            category="Food"
        )

        data = budget_to_dict(budget)

        self.assertIsInstance(data, dict)

    def test_budget_to_dict_converts_amount_to_string(self):
        budget = Budget(
            budget_id=1,
            budget_type="category",
            amount=Decimal("10000.50"),
            month=12,
            year=2026,
            category="Food"
        )

        data = budget_to_dict(budget)

        self.assertEqual(data["amount"], "10000.50")
        self.assertIsInstance(data["amount"], str)

    def test_budget_to_dict_converts_all_fields(self):
        budget = Budget(
            budget_id=1,
            budget_type="category",
            amount=Decimal("10000.00"),
            month=12,
            year=2026,
            category="Food"
        )

        expected_data = {
            "budget_id": 1,
            "budget_type": "category",
            "amount": "10000.00",
            "month": 12,
            "year": 2026,
            "category": "Food"
        }

        data = budget_to_dict(budget)

        self.assertEqual(data, expected_data)

    def test_budget_to_dict_preserves_none_category(self):
        budget = Budget(
            budget_id=1,
            budget_type="overall",
            amount=Decimal("50000.00"),
            month=12,
            year=2026,
            category=None
        )

        data = budget_to_dict(budget)

        self.assertIsNone(data["category"])

    # Tests for dict_to_budget()

    def test_dict_to_budget_returns_budget_object(self):
        data = {
            "budget_id": 1,
            "budget_type": "category",
            "amount": "10000.00",
            "month": 12,
            "year": 2026,
            "category": "Food"
        }

        budget = dict_to_budget(data)

        self.assertIsInstance(budget, Budget)

    def test_dict_to_budget_converts_amount_to_decimal(self):
        data = {
            "budget_id": 1,
            "budget_type": "category",
            "amount": "10000.50",
            "month": 12,
            "year": 2026,
            "category": "Food"
        }

        budget = dict_to_budget(data)

        self.assertEqual(budget.amount, Decimal("10000.50"))
        self.assertIsInstance(budget.amount, Decimal)

    def test_dict_to_budget_preserves_none_category(self):
        data = {
            "budget_id": 1,
            "budget_type": "overall",
            "amount": "50000.00",
            "month": 12,
            "year": 2026,
            "category": None
        }

        budget = dict_to_budget(data)

        self.assertIsNone(budget.category)

    # Tests for load_budgets()

    def test_load_returns_empty_list_when_file_is_missing(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "budgets.json"

            with patch(
                "expense_tracker.storage.budget_storage.get_budget_file",
                return_value=file_path
            ):
                budgets = load_budgets()

            self.assertEqual(budgets, [])
            self.assertTrue(file_path.exists())

    def test_load_returns_multiple_budget_objects(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "budgets.json"

            data = [
                {
                    "budget_id": 1,
                    "budget_type": "overall",
                    "amount": "50000.00",
                    "month": 12,
                    "year": 2026,
                    "category": None
                },
                {
                    "budget_id": 2,
                    "budget_type": "category",
                    "amount": "10000.00",
                    "month": 12,
                    "year": 2026,
                    "category": "Food"
                }
            ]

            file_path.write_text(json.dumps(data), encoding="utf-8")

            with patch(
                "expense_tracker.storage.budget_storage.get_budget_file",
                return_value=file_path
            ):
                budgets = load_budgets()

            self.assertEqual(len(budgets), 2)
            self.assertIsInstance(budgets[0], Budget)
            self.assertIsInstance(budgets[1], Budget)
            self.assertEqual(budgets[0].amount, Decimal("50000.00"))
            self.assertEqual(budgets[1].amount, Decimal("10000.00"))
            self.assertIsNone(budgets[0].category)
            self.assertEqual(budgets[1].category, "Food")

    def test_load_rejects_invalid_budget_data(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "budgets.json"

            data = [
                {
                    "budget_id": 1,
                    "budget_type": "category",
                    "amount": "0.00",
                    "month": 12,
                    "year": 2026,
                    "category": "Food"
                }
            ]

            file_path.write_text(json.dumps(data), encoding="utf-8")

            with patch(
                "expense_tracker.storage.budget_storage.get_budget_file",
                return_value=file_path
            ):
                with self.assertRaises(ValueError):
                    load_budgets()

    # Tests for save_budgets()

    def test_save_creates_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "budgets.json"

            with patch(
                "expense_tracker.storage.budget_storage.get_budget_file",
                return_value=file_path
            ):
                save_budgets([])

            self.assertTrue(file_path.exists())

    def test_save_writes_multiple_budgets(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "budgets.json"

            budgets = [
                Budget(
                    budget_id=1,
                    budget_type="overall",
                    amount=Decimal("50000.00"),
                    month=12,
                    year=2026,
                    category=None
                ),
                Budget(
                    budget_id=2,
                    budget_type="category",
                    amount=Decimal("10000.00"),
                    month=12,
                    year=2026,
                    category="Food"
                )
            ]

            with patch(
                "expense_tracker.storage.budget_storage.get_budget_file",
                return_value=file_path
            ):
                save_budgets(budgets)

            with file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            self.assertEqual(len(data), 2)
            self.assertEqual(data[0]["amount"], "50000.00")
            self.assertEqual(data[1]["amount"], "10000.00")
            self.assertIsNone(data[0]["category"])
            self.assertEqual(data[1]["category"], "Food")

    def test_save_and_load_preserve_budgets(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "budgets.json"

            budgets = [
                Budget(
                    budget_id=1,
                    budget_type="overall",
                    amount=Decimal("50000.50"),
                    month=12,
                    year=2026,
                    category=None
                ),
                Budget(
                    budget_id=2,
                    budget_type="category",
                    amount=Decimal("10000.25"),
                    month=12,
                    year=2026,
                    category="Food"
                )
            ]

            with patch(
                "expense_tracker.storage.budget_storage.get_budget_file",
                return_value=file_path
            ):
                save_budgets(budgets)
                loaded_budgets = load_budgets()

            self.assertEqual(loaded_budgets, budgets)


if __name__ == "__main__":
    unittest.main()
