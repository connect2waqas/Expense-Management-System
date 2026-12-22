
import unittest

from decimal import Decimal
from io import StringIO
from contextlib import redirect_stdout
from unittest.mock import patch

from expense_tracker.models.budget import Budget

from expense_tracker.cli.budget_menu import (
    display_budget,
    display_budgets,
    add_budget_menu,
    view_budgets_menu,
    view_budget_summary_menu,
    update_budget_menu,
    delete_budget_menu,
    budget_menu,
)


class TestBudgetMenu(unittest.TestCase):

    def setUp(self):
        self.overall_budget = Budget(
            budget_id=1,
            budget_type="overall",
            amount=Decimal("50000.00"),
            month=12,
            year=2026,
        )

        self.category_budget = Budget(
            budget_id=2,
            budget_type="category",
            amount=Decimal("15000.00"),
            month=12,
            year=2026,
            category="Food",
        )

    def test_display_budget_displays_all_fields(self):
        output = StringIO()

        with redirect_stdout(output):
            display_budget(self.category_budget)

        result = output.getvalue()

        self.assertIn("Budget ID   : 2", result)
        self.assertIn("Budget Type : category", result)
        self.assertIn("PKR 15000.00", result)
        self.assertIn("Month       : 12", result)
        self.assertIn("Year        : 2026", result)
        self.assertIn("Category    : Food", result)

    def test_display_budgets_displays_empty_message(self):
        output = StringIO()

        with redirect_stdout(output):
            display_budgets([])

        self.assertIn("No budgets found.", output.getvalue())

    def test_display_budgets_displays_multiple_budgets(self):
        output = StringIO()

        with redirect_stdout(output):
            display_budgets([
                self.overall_budget,
                self.category_budget,
            ])

        result = output.getvalue()

        self.assertIn("BUDGET RECORDS", result)
        self.assertIn("Food", result)
        self.assertIn("Overall", result)
        self.assertIn("Total budgets: 2", result)

    def test_add_budget_menu_creates_overall_budget(self):
        with patch(
            "expense_tracker.cli.budget_menu.get_choice_input",
            return_value="overall",
        ), patch(
            "expense_tracker.cli.budget_menu.get_amount_input",
            return_value=Decimal("50000.00"),
        ), patch(
            "expense_tracker.cli.budget_menu.get_integer_input",
            side_effect=[12, 2026],
        ), patch(
            "expense_tracker.cli.budget_menu.add_budget",
            return_value=self.overall_budget,
        ) as add_mock:

            output = StringIO()

            with redirect_stdout(output):
                add_budget_menu()

        add_mock.assert_called_once_with(
            budget_type="overall",
            amount=Decimal("50000.00"),
            month=12,
            year=2026,
            category=None,
        )

        self.assertIn("Budget created successfully!", output.getvalue())

    def test_add_budget_menu_creates_category_budget(self):
        with patch(
            "expense_tracker.cli.budget_menu.get_choice_input",
            side_effect=["category", "Food"],
        ), patch(
            "expense_tracker.cli.budget_menu.get_amount_input",
            return_value=Decimal("15000.00"),
        ), patch(
            "expense_tracker.cli.budget_menu.get_integer_input",
            side_effect=[12, 2026],
        ), patch(
            "expense_tracker.cli.budget_menu.add_budget",
            return_value=self.category_budget,
        ) as add_mock:

            output = StringIO()

            with redirect_stdout(output):
                add_budget_menu()

        add_mock.assert_called_once_with(
            budget_type="category",
            amount=Decimal("15000.00"),
            month=12,
            year=2026,
            category="Food",
        )

        self.assertIn("Budget created successfully!", output.getvalue())

    def test_add_budget_menu_handles_service_error(self):
        with patch(
            "expense_tracker.cli.budget_menu.get_choice_input",
            return_value="overall",
        ), patch(
            "expense_tracker.cli.budget_menu.get_amount_input",
            return_value=Decimal("50000.00"),
        ), patch(
            "expense_tracker.cli.budget_menu.get_integer_input",
            side_effect=[12, 2026],
        ), patch(
            "expense_tracker.cli.budget_menu.add_budget",
            side_effect=ValueError("Duplicate budget"),
        ):

            output = StringIO()

            with redirect_stdout(output):
                add_budget_menu()

        self.assertIn("Unable to create budget", output.getvalue())

    def test_view_budgets_menu_displays_budgets(self):
        with patch(
            "expense_tracker.cli.budget_menu.get_budgets",
            return_value=[self.overall_budget],
        ):

            output = StringIO()

            with redirect_stdout(output):
                view_budgets_menu()

        self.assertIn("BUDGET RECORDS", output.getvalue())

    def test_view_budgets_menu_handles_service_error(self):
        with patch(
            "expense_tracker.cli.budget_menu.get_budgets",
            side_effect=OSError("Storage unavailable"),
        ):

            output = StringIO()

            with redirect_stdout(output):
                view_budgets_menu()

        self.assertIn("Unable to retrieve budgets", output.getvalue())

    def test_view_budget_summary_menu_displays_summary(self):
        summary = {
            "budget_id": 2,
            "budget_type": "category",
            "category": "Food",
            "month": 12,
            "budget_amount": Decimal("15000.00"),
            "total_spending": Decimal("5000.00"),
            "remaining_budget": Decimal("10000.00"),
            "budget_limit_reached": False,
        }

        with patch(
            "expense_tracker.cli.budget_menu.get_integer_input",
            return_value=2,
        ), patch(
            "expense_tracker.cli.budget_menu.get_budget_by_id",
            return_value=self.category_budget,
        ), patch(
            "expense_tracker.cli.budget_menu.get_budget_summary",
            return_value=summary,
        ):

            output = StringIO()

            with redirect_stdout(output):
                view_budget_summary_menu()

        result = output.getvalue()

        self.assertIn("BUDGET SUMMARY", result)
        self.assertIn("PKR 15000.00", result)
        self.assertIn("PKR 5000.00", result)
        self.assertIn("Within budget.", result)

    def test_view_budget_summary_menu_handles_missing_budget(self):
        with patch(
            "expense_tracker.cli.budget_menu.get_integer_input",
            return_value=100,
        ), patch(
            "expense_tracker.cli.budget_menu.get_budget_by_id",
            return_value=None,
        ), patch(
            "expense_tracker.cli.budget_menu.get_budget_summary",
        ) as summary_mock:

            output = StringIO()

            with redirect_stdout(output):
                view_budget_summary_menu()

        summary_mock.assert_not_called()
        self.assertIn("Budget not found.", output.getvalue())

    def test_view_budget_summary_menu_detects_overspending(self):
        summary = {
            "budget_id": 2,
            "budget_type": "category",
            "category": "Food",
            "month": 12,
            "budget_amount": Decimal("15000.00"),
            "total_spending": Decimal("18000.00"),
            "remaining_budget": Decimal("-3000.00"),
            "budget_limit_reached": True,
        }

        with patch(
            "expense_tracker.cli.budget_menu.get_integer_input",
            return_value=2,
        ), patch(
            "expense_tracker.cli.budget_menu.get_budget_by_id",
            return_value=self.category_budget,
        ), patch(
            "expense_tracker.cli.budget_menu.get_budget_summary",
            return_value=summary,
        ):

            output = StringIO()

            with redirect_stdout(output):
                view_budget_summary_menu()

        self.assertIn("Budget exceeded.", output.getvalue())

    def test_update_budget_menu_updates_amount(self):
        updated_budget = Budget(
            budget_id=1,
            budget_type="overall",
            amount=Decimal("60000.00"),
            month=12,
            year=2026,
        )

        with patch(
            "expense_tracker.cli.budget_menu.get_integer_input",
            return_value=1,
        ), patch(
            "expense_tracker.cli.budget_menu.get_budget_by_id",
            return_value=self.overall_budget,
        ), patch(
            "expense_tracker.cli.budget_menu.get_amount_input",
            return_value=Decimal("60000.00"),
        ), patch(
            "expense_tracker.cli.budget_menu.update_budget",
            return_value=updated_budget,
        ) as update_mock:

            output = StringIO()

            with redirect_stdout(output):
                update_budget_menu()

        update_mock.assert_called_once_with(
            budget_id=1,
            amount=Decimal("60000.00"),
        )

        self.assertIn("Budget updated successfully!", output.getvalue())

    def test_update_budget_menu_handles_missing_budget(self):
        with patch(
            "expense_tracker.cli.budget_menu.get_integer_input",
            return_value=100,
        ), patch(
            "expense_tracker.cli.budget_menu.get_budget_by_id",
            return_value=None,
        ), patch(
            "expense_tracker.cli.budget_menu.update_budget",
        ) as update_mock:

            output = StringIO()

            with redirect_stdout(output):
                update_budget_menu()

        update_mock.assert_not_called()
        self.assertIn("Budget not found.", output.getvalue())

    def test_delete_budget_menu_cancels_deletion(self):
        with patch(
            "expense_tracker.cli.budget_menu.get_integer_input",
            return_value=1,
        ), patch(
            "expense_tracker.cli.budget_menu.get_budget_by_id",
            return_value=self.overall_budget,
        ), patch(
            "expense_tracker.cli.budget_menu.get_yes_no_input",
            return_value=False,
        ), patch(
            "expense_tracker.cli.budget_menu.delete_budget",
        ) as delete_mock:

            output = StringIO()

            with redirect_stdout(output):
                delete_budget_menu()

        delete_mock.assert_not_called()
        self.assertIn("Budget deletion cancelled.", output.getvalue())

    def test_delete_budget_menu_deletes_successfully(self):
        with patch(
            "expense_tracker.cli.budget_menu.get_integer_input",
            return_value=1,
        ), patch(
            "expense_tracker.cli.budget_menu.get_budget_by_id",
            return_value=self.overall_budget,
        ), patch(
            "expense_tracker.cli.budget_menu.get_yes_no_input",
            return_value=True,
        ), patch(
            "expense_tracker.cli.budget_menu.delete_budget",
            return_value=True,
        ) as delete_mock:

            output = StringIO()

            with redirect_stdout(output):
                delete_budget_menu()

        delete_mock.assert_called_once_with(1)
        self.assertIn("Budget deleted successfully!", output.getvalue())

    def test_delete_budget_menu_handles_missing_budget(self):
        with patch(
            "expense_tracker.cli.budget_menu.get_integer_input",
            return_value=100,
        ), patch(
            "expense_tracker.cli.budget_menu.get_budget_by_id",
            return_value=None,
        ), patch(
            "expense_tracker.cli.budget_menu.delete_budget",
        ) as delete_mock:

            output = StringIO()

            with redirect_stdout(output):
                delete_budget_menu()

        delete_mock.assert_not_called()
        self.assertIn("Budget not found.", output.getvalue())

    def test_budget_menu_dispatches_add_budget(self):
        with patch(
            "expense_tracker.cli.budget_menu.get_choice_input",
            side_effect=["Add budget", "Return to main menu"],
        ), patch(
            "expense_tracker.cli.budget_menu.add_budget_menu",
        ) as add_mock:

            output = StringIO()

            with redirect_stdout(output):
                budget_menu()

        add_mock.assert_called_once_with()
        self.assertIn("Returning to main menu...", output.getvalue())


if __name__ == "__main__":
    unittest.main()
