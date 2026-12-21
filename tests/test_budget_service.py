
import unittest

from decimal import Decimal
from unittest.mock import patch

from expense_tracker.models.budget import Budget
from expense_tracker.models.transaction import Transaction
from expense_tracker.services.budget_service import (
    add_budget,
    get_budgets,
    get_budget_by_id,
    update_budget,
    delete_budget,
    get_budget_summary
)


class TestBudgetService(unittest.TestCase):

    # Tests for add_budget()

    def test_add_budget_creates_first_budget(self):
        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[]
        ), patch(
            "expense_tracker.services.budget_service.save_budgets"
        ) as save_mock:

            budget = add_budget(
                budget_type="category",
                amount=Decimal("10000.00"),
                month=12,
                year=2026,
                category="Food"
            )

        self.assertIsInstance(budget, Budget)
        self.assertEqual(budget.budget_id, 1)
        self.assertEqual(budget.amount, Decimal("10000.00"))
        save_mock.assert_called_once_with([budget])

    def test_add_budget_generates_next_id(self):
        existing_budget = Budget(
            budget_id=5,
            budget_type="overall",
            amount=Decimal("50000.00"),
            month=11,
            year=2026,
            category=None
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[existing_budget]
        ), patch(
            "expense_tracker.services.budget_service.save_budgets"
        ) as save_mock:

            budget = add_budget(
                budget_type="category",
                amount=Decimal("10000.00"),
                month=12,
                year=2026,
                category="Food"
            )

        self.assertEqual(budget.budget_id, 6)

        saved_budgets = save_mock.call_args.args[0]

        self.assertEqual(len(saved_budgets), 2)
        self.assertEqual(saved_budgets[0], existing_budget)
        self.assertEqual(saved_budgets[1], budget)

    def test_add_budget_rejects_duplicate_overall_budget(self):
        existing_budget = Budget(
            budget_id=1,
            budget_type="overall",
            amount=Decimal("50000.00"),
            month=12,
            year=2026,
            category=None
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[existing_budget]
        ), patch(
            "expense_tracker.services.budget_service.save_budgets"
        ) as save_mock:

            with self.assertRaises(ValueError):
                add_budget(
                    budget_type="overall",
                    amount=Decimal("60000.00"),
                    month=12,
                    year=2026
                )

        save_mock.assert_not_called()

    def test_add_budget_rejects_duplicate_category_budget(self):
        existing_budget = Budget(
            budget_id=1,
            budget_type="category",
            amount=Decimal("10000.00"),
            month=12,
            year=2026,
            category="Food"
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[existing_budget]
        ), patch(
            "expense_tracker.services.budget_service.save_budgets"
        ) as save_mock:

            with self.assertRaises(ValueError):
                add_budget(
                    budget_type="category",
                    amount=Decimal("15000.00"),
                    month=12,
                    year=2026,
                    category="Food"
                )

        save_mock.assert_not_called()

    def test_add_budget_allows_different_category_same_period(self):
        existing_budget = Budget(
            budget_id=1,
            budget_type="category",
            amount=Decimal("10000.00"),
            month=12,
            year=2026,
            category="Food"
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[existing_budget]
        ), patch(
            "expense_tracker.services.budget_service.save_budgets"
        ) as save_mock:

            budget = add_budget(
                budget_type="category",
                amount=Decimal("5000.00"),
                month=12,
                year=2026,
                category="Transport"
            )

        self.assertEqual(budget.category, "Transport")
        self.assertEqual(budget.budget_id, 2)
        save_mock.assert_called_once()

    def test_add_budget_allows_category_with_existing_overall_budget(self):
        existing_budget = Budget(
            budget_id=1,
            budget_type="overall",
            amount=Decimal("50000.00"),
            month=12,
            year=2026,
            category=None
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[existing_budget]
        ), patch(
            "expense_tracker.services.budget_service.save_budgets"
        ) as save_mock:

            budget = add_budget(
                budget_type="category",
                amount=Decimal("10000.00"),
                month=12,
                year=2026,
                category="Food"
            )

        self.assertEqual(budget.budget_type, "category")
        self.assertEqual(budget.category, "Food")
        save_mock.assert_called_once()

    # Tests for get_budgets()

    def test_get_budgets_returns_all_budgets(self):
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
            "expense_tracker.services.budget_service.load_budgets",
            return_value=budgets
        ):
            result = get_budgets()

        self.assertEqual(result, budgets)
        self.assertEqual(len(result), 2)

    # Tests for get_budget_by_id()

    def test_get_budget_by_id_returns_matching_budget(self):
        budget = Budget(
            budget_id=1,
            budget_type="category",
            amount=Decimal("10000.00"),
            month=12,
            year=2026,
            category="Food"
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[budget]
        ):
            result = get_budget_by_id(1)

        self.assertEqual(result, budget)

    def test_get_budget_by_id_returns_none_when_not_found(self):
        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[]
        ):
            result = get_budget_by_id(100)

        self.assertIsNone(result)

    # Tests for update_budget()

    def test_update_budget_updates_existing_budget(self):
        original_budget = Budget(
            budget_id=1,
            budget_type="category",
            amount=Decimal("10000.00"),
            month=12,
            year=2026,
            category="Food"
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[original_budget]
        ), patch(
            "expense_tracker.services.budget_service.save_budgets"
        ) as save_mock:

            updated_budget = update_budget(
                budget_id=1,
                amount=Decimal("15000.00")
            )

        self.assertEqual(updated_budget.budget_id, 1)
        self.assertEqual(updated_budget.amount, Decimal("15000.00"))
        self.assertEqual(updated_budget.budget_type, "category")
        self.assertEqual(updated_budget.month, 12)
        self.assertEqual(updated_budget.year, 2026)
        self.assertEqual(updated_budget.category, "Food")

        save_mock.assert_called_once_with([updated_budget])

    def test_update_budget_returns_none_when_not_found(self):
        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[]
        ), patch(
            "expense_tracker.services.budget_service.save_budgets"
        ) as save_mock:

            result = update_budget(
                budget_id=100,
                amount=Decimal("15000.00")
            )

        self.assertIsNone(result)
        save_mock.assert_not_called()

    def test_update_budget_rejects_invalid_amount(self):
        budget = Budget(
            budget_id=1,
            budget_type="category",
            amount=Decimal("10000.00"),
            month=12,
            year=2026,
            category="Food"
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[budget]
        ), patch(
            "expense_tracker.services.budget_service.save_budgets"
        ) as save_mock:

            with self.assertRaises(ValueError):
                update_budget(
                    budget_id=1,
                    amount=Decimal("0.00")
                )

        save_mock.assert_not_called()

    # Tests for delete_budget()

    def test_delete_budget_removes_existing_budget(self):
        budget = Budget(
            budget_id=1,
            budget_type="category",
            amount=Decimal("10000.00"),
            month=12,
            year=2026,
            category="Food"
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[budget]
        ), patch(
            "expense_tracker.services.budget_service.save_budgets"
        ) as save_mock:

            result = delete_budget(1)

        self.assertTrue(result)
        save_mock.assert_called_once_with([])

    def test_delete_budget_returns_false_when_not_found(self):
        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[]
        ), patch(
            "expense_tracker.services.budget_service.save_budgets"
        ) as save_mock:

            result = delete_budget(100)

        self.assertFalse(result)
        save_mock.assert_not_called()

    # Tests for get_budget_summary()

    def test_get_budget_summary_calculates_overall_spending(self):
        budget = Budget(
            budget_id=1,
            budget_type="overall",
            amount=Decimal("50000.00"),
            month=12,
            year=2026,
            category=None
        )

        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("1000.00"),
                category="Food",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("2500.00"),
                category="Transport",
                date="2026-12-15"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="income",
                amount=Decimal("50000.00"),
                category="Salary",
                date="2026-12-10"
            ),
            Transaction(
                transaction_id=4,
                transaction_type="expense",
                amount=Decimal("3000.00"),
                category="Food",
                date="2026-11-20"
            ),
            Transaction(
                transaction_id=5,
                transaction_type="expense",
                amount=Decimal("4000.00"),
                category="Food",
                date="2025-12-20"
            )
        ]

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[budget]
        ), patch(
            "expense_tracker.services.budget_service.load_transactions",
            return_value=transactions
        ):
            summary = get_budget_summary(1)

        self.assertEqual(summary["total_spending"], Decimal("3500.00"))
        self.assertEqual(summary["remaining_budget"], Decimal("46500.00"))
        self.assertFalse(summary["budget_limit_reached"])

    def test_get_budget_summary_calculates_category_spending(self):
        budget = Budget(
            budget_id=1,
            budget_type="category",
            amount=Decimal("10000.00"),
            month=12,
            year=2026,
            category="Food"
        )

        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("3000.00"),
                category="Food",
                date="2026-12-15"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="expense",
                amount=Decimal("4000.00"),
                category="Transport",
                date="2026-12-10"
            ),
            Transaction(
                transaction_id=4,
                transaction_type="income",
                amount=Decimal("50000.00"),
                category="Salary",
                date="2026-12-20"
            )
        ]

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[budget]
        ), patch(
            "expense_tracker.services.budget_service.load_transactions",
            return_value=transactions
        ):
            summary = get_budget_summary(1)

        self.assertEqual(summary["total_spending"], Decimal("5000.00"))
        self.assertEqual(summary["remaining_budget"], Decimal("5000.00"))

    def test_get_budget_summary_returns_zero_spending_when_no_transactions(self):
        budget = Budget(
            budget_id=1,
            budget_type="overall",
            amount=Decimal("50000.00"),
            month=12,
            year=2026,
            category=None
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[budget]
        ), patch(
            "expense_tracker.services.budget_service.load_transactions",
            return_value=[]
        ):
            summary = get_budget_summary(1)

        self.assertEqual(summary["total_spending"], Decimal("0.00"))
        self.assertEqual(summary["remaining_budget"], Decimal("50000.00"))
        self.assertFalse(summary["budget_limit_reached"])

    def test_get_budget_summary_detects_exact_budget_limit(self):
        budget = Budget(
            budget_id=1,
            budget_type="category",
            amount=Decimal("10000.00"),
            month=12,
            year=2026,
            category="Food"
        )

        transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("10000.00"),
            category="Food",
            date="2026-12-15"
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[budget]
        ), patch(
            "expense_tracker.services.budget_service.load_transactions",
            return_value=[transaction]
        ):
            summary = get_budget_summary(1)

        self.assertEqual(summary["total_spending"], Decimal("10000.00"))
        self.assertEqual(summary["remaining_budget"], Decimal("0.00"))
        self.assertTrue(summary["budget_limit_reached"])

    def test_get_budget_summary_detects_overspending(self):
        budget = Budget(
            budget_id=1,
            budget_type="overall",
            amount=Decimal("10000.00"),
            month=12,
            year=2026,
            category=None
        )

        transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("12000.00"),
            category="Food",
            date="2026-12-15"
        )

        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[budget]
        ), patch(
            "expense_tracker.services.budget_service.load_transactions",
            return_value=[transaction]
        ):
            summary = get_budget_summary(1)

        self.assertEqual(summary["total_spending"], Decimal("12000.00"))
        self.assertEqual(summary["remaining_budget"], Decimal("-2000.00"))
        self.assertTrue(summary["budget_limit_reached"])

    def test_get_budget_summary_returns_none_when_budget_not_found(self):
        with patch(
            "expense_tracker.services.budget_service.load_budgets",
            return_value=[]
        ), patch(
            "expense_tracker.services.budget_service.load_transactions"
        ) as transactions_mock:

            summary = get_budget_summary(100)

        self.assertIsNone(summary)
        transactions_mock.assert_not_called()


if __name__ == "__main__":
    unittest.main()
