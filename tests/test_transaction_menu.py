
import unittest

from decimal import Decimal
from io import StringIO
from contextlib import redirect_stdout
from unittest.mock import patch

from expense_tracker.models.transaction import Transaction

from expense_tracker.cli.transaction_menu import (
    display_transaction,
    display_transactions,
    add_transaction_menu,
    view_transactions_menu,
    search_transactions_menu,
    update_transaction_menu,
    delete_transaction_menu,
    transaction_menu
)


class TestTransactionMenu(unittest.TestCase):

    def setUp(self):
        self.transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("1500.00"),
            category="Food",
            date="2026-12-22",
            description="Lunch"
        )

    # Tests for display_transaction()

    def test_display_transaction_displays_all_fields(self):
        output = StringIO()

        with redirect_stdout(output):
            display_transaction(self.transaction)

        result = output.getvalue()

        self.assertIn("Transaction ID : 1", result)
        self.assertIn("Type           : expense", result)
        self.assertIn("Amount         : PKR 1500.00", result)
        self.assertIn("Category       : Food", result)
        self.assertIn("Date           : 2026-12-22", result)
        self.assertIn("Description    : Lunch", result)

    # Tests for display_transactions()

    def test_display_transactions_displays_multiple_transactions(self):
        transactions = [
            self.transaction,
            Transaction(
                transaction_id=2,
                transaction_type="income",
                amount=Decimal("50000.00"),
                category="Salary",
                date="2026-12-22",
                description="Monthly salary"
            )
        ]

        output = StringIO()

        with redirect_stdout(output):
            display_transactions(transactions)

        result = output.getvalue()

        self.assertIn("TRANSACTION RECORDS", result)
        self.assertIn("Lunch", result)
        self.assertIn("Monthly salary", result)
        self.assertIn("Total transactions: 2", result)

    def test_display_transactions_displays_empty_message(self):
        output = StringIO()

        with redirect_stdout(output):
            display_transactions([])

        self.assertIn("No transactions found.", output.getvalue())

    # Tests for add_transaction_menu()

    def test_add_transaction_menu_adds_income_successfully(self):
        income_transaction = Transaction(
            transaction_id=2,
            transaction_type="income",
            amount=Decimal("50000.00"),
            category="Salary",
            date="2026-12-22",
            description="Monthly salary"
        )

        with patch(
            "expense_tracker.cli.transaction_menu.get_amount_input",
            return_value=Decimal("50000.00")
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_category",
            return_value="Salary"
        ), patch(
            "expense_tracker.cli.transaction_menu.get_date_input",
            return_value="2026-12-22"
        ), patch(
            "expense_tracker.cli.transaction_menu.get_optional_input",
            return_value="Monthly salary"
        ), patch(
            "expense_tracker.cli.transaction_menu.add_transaction",
            return_value=income_transaction
        ) as add_mock:

            output = StringIO()

            with redirect_stdout(output):
                add_transaction_menu("income")

        add_mock.assert_called_once_with(
            transaction_type="income",
            amount=Decimal("50000.00"),
            category="Salary",
            date="2026-12-22",
            description="Monthly salary"
        )

        self.assertIn(
            "Transaction added successfully!",
            output.getvalue()
        )

    def test_add_transaction_menu_handles_service_error(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_amount_input",
            return_value=Decimal("1500.00")
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_category",
            return_value="Food"
        ), patch(
            "expense_tracker.cli.transaction_menu.get_date_input",
            return_value="2026-12-22"
        ), patch(
            "expense_tracker.cli.transaction_menu.get_optional_input",
            return_value="Lunch"
        ), patch(
            "expense_tracker.cli.transaction_menu.add_transaction",
            side_effect=OSError("Storage unavailable")
        ):

            output = StringIO()

            with redirect_stdout(output):
                add_transaction_menu("expense")

        self.assertIn(
            "Unable to add transaction",
            output.getvalue()
        )

    # Tests for view_transactions_menu()

    def test_view_transactions_menu_displays_transactions(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_transactions",
            return_value=[self.transaction]
        ):
            output = StringIO()

            with redirect_stdout(output):
                view_transactions_menu()

        self.assertIn("TRANSACTION RECORDS", output.getvalue())
        self.assertIn("Lunch", output.getvalue())

    def test_view_transactions_menu_handles_storage_error(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_transactions",
            side_effect=OSError("Storage unavailable")
        ):
            output = StringIO()

            with redirect_stdout(output):
                view_transactions_menu()

        self.assertIn(
            "Unable to retrieve transactions",
            output.getvalue()
        )

    # Tests for search_transactions_menu()

    def test_search_transactions_menu_searches_by_id(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_choice_input",
            return_value="Search by transaction ID"
        ), patch(
            "expense_tracker.cli.transaction_menu.get_integer_input",
            return_value=1
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_by_id",
            return_value=self.transaction
        ) as get_mock:

            output = StringIO()

            with redirect_stdout(output):
                search_transactions_menu()

        get_mock.assert_called_once_with(1)
        self.assertIn("Lunch", output.getvalue())

    def test_search_transactions_menu_handles_missing_id(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_choice_input",
            return_value="Search by transaction ID"
        ), patch(
            "expense_tracker.cli.transaction_menu.get_integer_input",
            return_value=100
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_by_id",
            return_value=None
        ):

            output = StringIO()

            with redirect_stdout(output):
                search_transactions_menu()

        self.assertIn("Transaction not found.", output.getvalue())

    def test_search_transactions_menu_filters_by_category(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_choice_input",
            side_effect=["Filter by category", "Food"]
        ), patch(
            "expense_tracker.cli.transaction_menu.search_transactions",
            return_value=[self.transaction]
        ) as search_mock:

            output = StringIO()

            with redirect_stdout(output):
                search_transactions_menu()

        search_mock.assert_called_once_with(category="Food")
        self.assertIn("Lunch", output.getvalue())

    def test_search_transactions_menu_filters_by_date_range(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_choice_input",
            return_value="Filter by date range"
        ), patch(
            "expense_tracker.cli.transaction_menu.get_date_input",
            side_effect=["2026-12-01", "2026-12-31"]
        ), patch(
            "expense_tracker.cli.transaction_menu.search_transactions",
            return_value=[self.transaction]
        ) as search_mock:

            output = StringIO()

            with redirect_stdout(output):
                search_transactions_menu()

        search_mock.assert_called_once_with(
            start_date="2026-12-01",
            end_date="2026-12-31"
        )

        self.assertIn("Lunch", output.getvalue())

    # Tests for update_transaction_menu()

    def test_update_transaction_menu_handles_missing_transaction(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_integer_input",
            return_value=100
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_by_id",
            return_value=None
        ):

            output = StringIO()

            with redirect_stdout(output):
                update_transaction_menu()

        self.assertIn("Transaction not found.", output.getvalue())

    def test_update_transaction_menu_updates_only_amount(self):
        updated_transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("2000.00"),
            category="Food",
            date="2026-12-22",
            description="Lunch"
        )

        with patch(
            "expense_tracker.cli.transaction_menu.get_integer_input",
            return_value=1
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_by_id",
            return_value=self.transaction
        ), patch(
            "expense_tracker.cli.transaction_menu.get_yes_no_input",
            side_effect=[False, False, True, False, False]
        ), patch(
            "expense_tracker.cli.transaction_menu.get_amount_input",
            return_value=Decimal("2000.00")
        ), patch(
            "expense_tracker.cli.transaction_menu.update_transaction",
            return_value=updated_transaction
        ) as update_mock:

            output = StringIO()

            with redirect_stdout(output):
                update_transaction_menu()

        update_mock.assert_called_once_with(
            transaction_id=1,
            amount=Decimal("2000.00")
        )

        self.assertIn(
            "Transaction updated successfully!",
            output.getvalue()
        )

    def test_update_transaction_menu_can_clear_description(self):
        updated_transaction = Transaction(
            transaction_id=1,
            transaction_type="expense",
            amount=Decimal("1500.00"),
            category="Food",
            date="2026-12-22",
            description=""
        )

        with patch(
            "expense_tracker.cli.transaction_menu.get_integer_input",
            return_value=1
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_by_id",
            return_value=self.transaction
        ), patch(
            "expense_tracker.cli.transaction_menu.get_yes_no_input",
            side_effect=[False, False, False, False, True]
        ), patch(
            "expense_tracker.cli.transaction_menu.get_optional_input",
            return_value=""
        ), patch(
            "expense_tracker.cli.transaction_menu.update_transaction",
            return_value=updated_transaction
        ) as update_mock:

            output = StringIO()

            with redirect_stdout(output):
                update_transaction_menu()

        update_mock.assert_called_once_with(
            transaction_id=1,
            description=""
        )

        self.assertIn(
            "Transaction updated successfully!",
            output.getvalue()
        )

    def test_update_transaction_menu_handles_no_changes(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_integer_input",
            return_value=1
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_by_id",
            return_value=self.transaction
        ), patch(
            "expense_tracker.cli.transaction_menu.get_yes_no_input",
            return_value=False
        ), patch(
            "expense_tracker.cli.transaction_menu.update_transaction"
        ) as update_mock:

            output = StringIO()

            with redirect_stdout(output):
                update_transaction_menu()

        update_mock.assert_not_called()
        self.assertIn("No changes requested.", output.getvalue())

    def test_update_transaction_menu_changes_transaction_type(self):
        updated_transaction = Transaction(
            transaction_id=1,
            transaction_type="income",
            amount=Decimal("1500.00"),
            category="Salary",
            date="2026-12-22",
            description="Lunch"
        )

        with patch(
            "expense_tracker.cli.transaction_menu.get_integer_input",
            return_value=1
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_by_id",
            return_value=self.transaction
        ), patch(
            "expense_tracker.cli.transaction_menu.get_yes_no_input",
            side_effect=[True, False, False, False]
        ), patch(
            "expense_tracker.cli.transaction_menu.get_choice_input",
            return_value="income"
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_category",
            return_value="Salary"
        ), patch(
            "expense_tracker.cli.transaction_menu.update_transaction",
            return_value=updated_transaction
        ) as update_mock:

            output = StringIO()

            with redirect_stdout(output):
                update_transaction_menu()

        update_mock.assert_called_once_with(
            transaction_id=1,
            transaction_type="income",
            category="Salary"
        )

        self.assertIn(
            "Transaction updated successfully!",
            output.getvalue()
        )

    # Tests for delete_transaction_menu()

    def test_delete_transaction_menu_handles_missing_transaction(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_integer_input",
            return_value=100
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_by_id",
            return_value=None
        ), patch(
            "expense_tracker.cli.transaction_menu.delete_transaction"
        ) as delete_mock:

            output = StringIO()

            with redirect_stdout(output):
                delete_transaction_menu()

        delete_mock.assert_not_called()
        self.assertIn("Transaction not found.", output.getvalue())

    def test_delete_transaction_menu_cancels_deletion(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_integer_input",
            return_value=1
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_by_id",
            return_value=self.transaction
        ), patch(
            "expense_tracker.cli.transaction_menu.get_yes_no_input",
            return_value=False
        ), patch(
            "expense_tracker.cli.transaction_menu.delete_transaction"
        ) as delete_mock:

            output = StringIO()

            with redirect_stdout(output):
                delete_transaction_menu()

        delete_mock.assert_not_called()

        self.assertIn(
            "Transaction deletion cancelled.",
            output.getvalue()
        )

    def test_delete_transaction_menu_deletes_after_confirmation(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_integer_input",
            return_value=1
        ), patch(
            "expense_tracker.cli.transaction_menu.get_transaction_by_id",
            return_value=self.transaction
        ), patch(
            "expense_tracker.cli.transaction_menu.get_yes_no_input",
            return_value=True
        ), patch(
            "expense_tracker.cli.transaction_menu.delete_transaction",
            return_value=True
        ) as delete_mock:

            output = StringIO()

            with redirect_stdout(output):
                delete_transaction_menu()

        delete_mock.assert_called_once_with(1)

        self.assertIn(
            "Transaction deleted successfully!",
            output.getvalue()
        )

    # Tests for transaction_menu()

    def test_transaction_menu_returns_to_main_menu(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_choice_input",
            return_value="Return to main menu"
        ):

            output = StringIO()

            with redirect_stdout(output):
                transaction_menu()

        self.assertIn(
            "Returning to main menu...",
            output.getvalue()
        )

    def test_transaction_menu_dispatches_add_income(self):
        with patch(
            "expense_tracker.cli.transaction_menu.get_choice_input",
            side_effect=["Add income", "Return to main menu"]
        ), patch(
            "expense_tracker.cli.transaction_menu.add_transaction_menu"
        ) as add_mock:

            transaction_menu()

        add_mock.assert_called_once_with("income")


if __name__ == "__main__":
    unittest.main()
