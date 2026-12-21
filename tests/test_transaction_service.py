
import unittest

from decimal import Decimal
from unittest.mock import patch

from expense_tracker.models.transaction import Transaction
from expense_tracker.services.transaction_service import (
    add_transaction,
    get_transactions,
    get_transaction_by_id,
    update_transaction,
    delete_transaction,
    search_transactions
)


class TestTransactionService(unittest.TestCase):

    # Tests for add_transaction()

    def test_add_transaction_creates_first_transaction(self):
        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[]
        ), patch(
            "expense_tracker.services.transaction_service.save_transactions"
        ) as save_mock:

            transaction = add_transaction(
                transaction_type="expense",
                amount=Decimal("1500.00"),
                category="Food",
                date="2026-12-21",
                description="Lunch"
            )

        self.assertIsInstance(transaction, Transaction)
        self.assertEqual(transaction.transaction_id, 1)
        self.assertEqual(transaction.amount, Decimal("1500.00"))
        save_mock.assert_called_once()

    def test_add_transaction_generates_next_id(self):
        existing_transaction = Transaction(
            transaction_id=5,
            transaction_type="expense",
            amount=Decimal("500.00"),
            category="Food",
            date="2026-12-20",
            description="Breakfast"
        )

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[existing_transaction]
        ), patch(
            "expense_tracker.services.transaction_service.save_transactions"
        ) as save_mock:

            transaction = add_transaction(
                transaction_type="income",
                amount=Decimal("5000.00"),
                category="Freelancing",
                date="2026-12-21",
                description="Python project"
            )

        self.assertEqual(transaction.transaction_id, 6)

        saved_transactions = save_mock.call_args.args[0]

        self.assertEqual(len(saved_transactions), 2)
        self.assertEqual(saved_transactions[0], existing_transaction)
        self.assertEqual(saved_transactions[1], transaction)

    def test_add_transaction_rejects_invalid_data(self):
        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[]
        ), patch(
            "expense_tracker.services.transaction_service.save_transactions"
        ) as save_mock:

            with self.assertRaises(ValueError):
                add_transaction(
                    transaction_type="expense",
                    amount=Decimal("0.00"),
                    category="Food",
                    date="2026-12-21"
                )

        save_mock.assert_not_called()

    # Tests for get_transactions()

    def test_get_transactions_returns_all_transactions(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("1500.00"),
                category="Food",
                date="2026-12-21"
            )
        ]

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=transactions
        ):
            result = get_transactions()

        self.assertEqual(result, transactions)

    # Tests for get_transaction_by_id()

    def test_get_transaction_by_id_returns_matching_transaction(self):
        transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("1500.00"),
            category="Food",
            date="2026-12-21"
        )

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[transaction]
        ):
            result = get_transaction_by_id(1)

        self.assertEqual(result, transaction)

    def test_get_transaction_by_id_returns_none_when_not_found(self):
        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[]
        ):
            result = get_transaction_by_id(100)

        self.assertIsNone(result)

    # Tests for update_transaction()

    def test_update_transaction_updates_existing_transaction(self):
        original_transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("1500.00"),
            category="Food",
            date="2026-12-21",
            description="Lunch"
        )

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[original_transaction]
        ), patch(
            "expense_tracker.services.transaction_service.save_transactions"
        ) as save_mock:

            updated_transaction = update_transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-21",
                description="Dinner"
            )

        self.assertEqual(updated_transaction.transaction_id, 1)
        self.assertEqual(updated_transaction.amount, Decimal("2000.00"))
        self.assertEqual(updated_transaction.description, "Dinner")

        saved_transactions = save_mock.call_args.args[0]

        self.assertEqual(saved_transactions[0], updated_transaction)
        save_mock.assert_called_once()

    def test_update_transaction_preserves_original_id(self):
        original_transaction = Transaction(
            transaction_id=10,
            transaction_type="expense",
            amount=Decimal("1000.00"),
            category="Food",
            date="2026-12-21"
        )

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[original_transaction]
        ), patch(
            "expense_tracker.services.transaction_service.save_transactions"
        ):

            updated_transaction = update_transaction(
                transaction_id=10,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-21"
            )

        self.assertEqual(updated_transaction.transaction_id, 10)

    def test_update_transaction_returns_none_when_not_found(self):
        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[]
        ), patch(
            "expense_tracker.services.transaction_service.save_transactions"
        ) as save_mock:

            result = update_transaction(
                transaction_id=100,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-21"
            )

        self.assertIsNone(result)
        save_mock.assert_not_called()

    # Tests for delete_transaction()

    def test_delete_transaction_removes_existing_transaction(self):
        transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("1500.00"),
            category="Food",
            date="2026-12-21"
        )

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[transaction]
        ), patch(
            "expense_tracker.services.transaction_service.save_transactions"
        ) as save_mock:

            result = delete_transaction(1)

        self.assertTrue(result)
        save_mock.assert_called_once_with([])

    def test_delete_transaction_returns_false_when_not_found(self):
        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[]
        ), patch(
            "expense_tracker.services.transaction_service.save_transactions"
        ) as save_mock:

            result = delete_transaction(100)

        self.assertFalse(result)
        save_mock.assert_not_called()

    # Tests for search_transactions()

    def test_search_transactions_returns_all_when_no_filters(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("1500.00"),
                category="Food",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("500.00"),
                category="Transport",
                date="2026-12-05"
            )
        ]

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=transactions
        ):
            result = search_transactions()

        self.assertEqual(result, transactions)

    def test_search_transactions_filters_by_category(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("1500.00"),
                category="Food",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("500.00"),
                category="Transport",
                date="2026-12-05"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-10"
            )
        ]

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=transactions
        ):
            result = search_transactions(category="Food")

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0].transaction_id, 1)
        self.assertEqual(result[1].transaction_id, 3)

    def test_search_transactions_filters_by_date_range(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("500.00"),
                category="Food",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("1000.00"),
                category="Food",
                date="2026-12-10"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="expense",
                amount=Decimal("1500.00"),
                category="Food",
                date="2026-12-20"
            )
        ]

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=transactions
        ):
            result = search_transactions(
                start_date="2026-12-10",
                end_date="2026-12-20"
            )

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0].transaction_id, 2)
        self.assertEqual(result[1].transaction_id, 3)

    def test_search_transactions_filters_by_category_and_date(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("500.00"),
                category="Food",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("1000.00"),
                category="Transport",
                date="2026-12-10"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="expense",
                amount=Decimal("1500.00"),
                category="Food",
                date="2026-12-15"
            )
        ]

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=transactions
        ):
            result = search_transactions(
                category="Food",
                start_date="2026-12-10",
                end_date="2026-12-20"
            )

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].transaction_id, 3)

    def test_search_transactions_rejects_invalid_category(self):
        with self.assertRaises(ValueError):
            search_transactions(category="InvalidCategory")

    def test_search_transactions_rejects_non_string_category(self):
        with self.assertRaises(TypeError):
            search_transactions(category=123)

    def test_search_transactions_requires_both_dates(self):
        with self.assertRaises(ValueError):
            search_transactions(start_date="2026-12-01")

    def test_search_transactions_rejects_invalid_date(self):
        with self.assertRaises(ValueError):
            search_transactions(
                start_date="2026-02-30",
                end_date="2026-12-31"
            )

    def test_search_transactions_rejects_incorrect_date_format(self):
        with self.assertRaises(ValueError):
            search_transactions(
                start_date="20261201",
                end_date="20261231"
            )

    def test_search_transactions_rejects_start_date_after_end_date(self):
        with self.assertRaises(ValueError):
            search_transactions(
                start_date="2026-12-31",
                end_date="2026-12-01"
            )
    def test_update_transaction_preserves_other_fields(self):
        original_transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("1500.00"),
            category="Food",
            date="2026-12-21",
            description="Lunch"
        )

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[original_transaction]
        ), patch(
            "expense_tracker.services.transaction_service.save_transactions"
        ):

            updated_transaction = update_transaction(
                transaction_id=1,
                amount=Decimal("2000.00")
            )

        self.assertEqual(updated_transaction.amount, Decimal("2000.00"))
        self.assertEqual(updated_transaction.transaction_type, "expense")
        self.assertEqual(updated_transaction.category, "Food")
        self.assertEqual(updated_transaction.date, "2026-12-21")
        self.assertEqual(updated_transaction.description, "Lunch")
    def test_update_transaction_clears_description(self):
        original_transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("1500.00"),
            category="Food",
            date="2026-12-21",
            description="Lunch"
        )

        with patch(
            "expense_tracker.services.transaction_service.load_transactions",
            return_value=[original_transaction]
        ), patch(
            "expense_tracker.services.transaction_service.save_transactions"
        ):

            updated_transaction = update_transaction(
                transaction_id=1,
                description=""
            )

        self.assertEqual(updated_transaction.description, "")
if __name__ == "__main__":
    unittest.main()
