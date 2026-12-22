
import unittest

from decimal import Decimal
from io import StringIO
from contextlib import redirect_stdout
from unittest.mock import patch

from expense_tracker.cli.report_menu import (
    get_report_date_range,
    monthly_summary_menu,
    date_range_summary_menu,
    category_summary_menu,
    highest_spending_category_menu,
    transaction_counts_menu,
    report_menu,
)


class TestReportMenu(unittest.TestCase):

    def setUp(self):
        self.monthly_summary = {
            "month": 12,
            "year": 2026,
            "total_income": Decimal("50000.00"),
            "total_expenses": Decimal("15000.00"),
            "net_balance": Decimal("35000.00"),
            "income_transaction_count": 2,
            "expense_transaction_count": 5,
            "total_transaction_count": 7,
            "category_summary": {
                "Food": Decimal("5000.00"),
                "Transport": Decimal("3000.00"),
                "Education": Decimal("0.00"),
                "Shopping": Decimal("0.00"),
                "Healthcare": Decimal("0.00"),
                "Entertainment": Decimal("2000.00"),
                "Bills": Decimal("5000.00"),
                "Other": Decimal("0.00"),
            },
            "highest_spending_category": "Food",
        }

    def test_get_report_date_range_returns_dates(self):
        with patch(
            "expense_tracker.cli.report_menu.get_date_input",
            side_effect=["2026-12-01", "2026-12-31"],
        ) as date_mock:

            result = get_report_date_range()

        self.assertEqual(
            ("2026-12-01", "2026-12-31"),
            result,
        )
        self.assertEqual(2, date_mock.call_count)

    def test_monthly_summary_menu_displays_summary(self):
        with patch(
            "expense_tracker.cli.report_menu.get_integer_input",
            side_effect=[12, 2026],
        ), patch(
            "expense_tracker.cli.report_menu.get_monthly_summary",
            return_value=self.monthly_summary,
        ) as summary_mock:

            output = StringIO()

            with redirect_stdout(output):
                monthly_summary_menu()

        summary_mock.assert_called_once_with(12, 2026)

        result = output.getvalue()

        self.assertIn("MONTHLY SUMMARY", result)
        self.assertIn("PKR 50000.00", result)
        self.assertIn("PKR 15000.00", result)
        self.assertIn("PKR 35000.00", result)
        self.assertIn("Food", result)
        self.assertIn("Highest spending category: Food", result)

    def test_monthly_summary_menu_handles_service_error(self):
        with patch(
            "expense_tracker.cli.report_menu.get_integer_input",
            side_effect=[12, 2026],
        ), patch(
            "expense_tracker.cli.report_menu.get_monthly_summary",
            side_effect=ValueError("Invalid report period"),
        ):

            output = StringIO()

            with redirect_stdout(output):
                monthly_summary_menu()

        self.assertIn(
            "Unable to generate monthly summary",
            output.getvalue(),
        )

    def test_date_range_summary_menu_displays_totals(self):
        with patch(
            "expense_tracker.cli.report_menu.get_date_input",
            side_effect=["2026-12-01", "2026-12-31"],
        ), patch(
            "expense_tracker.cli.report_menu.get_total_income",
            return_value=Decimal("50000.00"),
        ) as income_mock, patch(
            "expense_tracker.cli.report_menu.get_total_expenses",
            return_value=Decimal("15000.00"),
        ) as expenses_mock, patch(
            "expense_tracker.cli.report_menu.get_net_balance",
            return_value=Decimal("35000.00"),
        ) as balance_mock:

            output = StringIO()

            with redirect_stdout(output):
                date_range_summary_menu()

        income_mock.assert_called_once_with(
            "2026-12-01",
            "2026-12-31",
        )
        expenses_mock.assert_called_once_with(
            "2026-12-01",
            "2026-12-31",
        )
        balance_mock.assert_called_once_with(
            "2026-12-01",
            "2026-12-31",
        )

        result = output.getvalue()

        self.assertIn("2026-12-01", result)
        self.assertIn("2026-12-31", result)
        self.assertIn("PKR 50000.00", result)
        self.assertIn("PKR 15000.00", result)
        self.assertIn("PKR 35000.00", result)

    def test_date_range_summary_menu_handles_service_error(self):
        with patch(
            "expense_tracker.cli.report_menu.get_date_input",
            side_effect=["2026-12-01", "2026-12-31"],
        ), patch(
            "expense_tracker.cli.report_menu.get_total_income",
            side_effect=OSError("Storage unavailable"),
        ):

            output = StringIO()

            with redirect_stdout(output):
                date_range_summary_menu()

        self.assertIn(
            "Unable to generate financial summary",
            output.getvalue(),
        )

    def test_category_summary_menu_displays_categories(self):
        category_totals = {
            "Food": Decimal("5000.00"),
            "Transport": Decimal("3000.00"),
            "Education": Decimal("0.00"),
            "Shopping": Decimal("0.00"),
            "Healthcare": Decimal("0.00"),
            "Entertainment": Decimal("2000.00"),
            "Bills": Decimal("5000.00"),
            "Other": Decimal("0.00"),
        }

        with patch(
            "expense_tracker.cli.report_menu.get_date_input",
            side_effect=["2026-12-01", "2026-12-31"],
        ), patch(
            "expense_tracker.cli.report_menu.get_category_summary",
            return_value=category_totals,
        ) as category_mock:

            output = StringIO()

            with redirect_stdout(output):
                category_summary_menu()

        category_mock.assert_called_once_with(
            "2026-12-01",
            "2026-12-31",
        )

        result = output.getvalue()

        self.assertIn("Food", result)
        self.assertIn("PKR 5000.00", result)
        self.assertIn("Total expenses", result)
        self.assertIn("PKR 15000.00", result)

    def test_category_summary_menu_handles_service_error(self):
        with patch(
            "expense_tracker.cli.report_menu.get_date_input",
            side_effect=["2026-12-01", "2026-12-31"],
        ), patch(
            "expense_tracker.cli.report_menu.get_category_summary",
            side_effect=ValueError("Invalid date range"),
        ):

            output = StringIO()

            with redirect_stdout(output):
                category_summary_menu()

        self.assertIn(
            "Unable to generate category summary",
            output.getvalue(),
        )

    def test_highest_spending_category_menu_displays_category(self):
        with patch(
            "expense_tracker.cli.report_menu.get_date_input",
            side_effect=["2026-12-01", "2026-12-31"],
        ), patch(
            "expense_tracker.cli.report_menu.get_highest_spending_category",
            return_value="Food",
        ) as category_mock:

            output = StringIO()

            with redirect_stdout(output):
                highest_spending_category_menu()

        category_mock.assert_called_once_with(
            "2026-12-01",
            "2026-12-31",
        )

        self.assertIn("Highest spending category: Food", output.getvalue())

    def test_highest_spending_category_menu_handles_no_expenses(self):
        with patch(
            "expense_tracker.cli.report_menu.get_date_input",
            side_effect=["2026-12-01", "2026-12-31"],
        ), patch(
            "expense_tracker.cli.report_menu.get_highest_spending_category",
            return_value=None,
        ):

            output = StringIO()

            with redirect_stdout(output):
                highest_spending_category_menu()

        self.assertIn(
            "No expenses found in the selected period.",
            output.getvalue(),
        )

    def test_transaction_counts_menu_displays_counts(self):
        counts = {
            "income_transaction_count": 2,
            "expense_transaction_count": 5,
            "total_transaction_count": 7,
        }

        with patch(
            "expense_tracker.cli.report_menu.get_date_input",
            side_effect=["2026-12-01", "2026-12-31"],
        ), patch(
            "expense_tracker.cli.report_menu.get_transaction_counts",
            return_value=counts,
        ) as counts_mock:

            output = StringIO()

            with redirect_stdout(output):
                transaction_counts_menu()

        counts_mock.assert_called_once_with(
            "2026-12-01",
            "2026-12-31",
        )

        result = output.getvalue()

        self.assertIn("Income transactions", result)
        self.assertIn("2", result)
        self.assertIn("Expense transactions", result)
        self.assertIn("5", result)
        self.assertIn("Total transactions", result)
        self.assertIn("7", result)

    def test_transaction_counts_menu_handles_service_error(self):
        with patch(
            "expense_tracker.cli.report_menu.get_date_input",
            side_effect=["2026-12-01", "2026-12-31"],
        ), patch(
            "expense_tracker.cli.report_menu.get_transaction_counts",
            side_effect=OSError("Storage unavailable"),
        ):

            output = StringIO()

            with redirect_stdout(output):
                transaction_counts_menu()

        self.assertIn(
            "Unable to retrieve transaction counts",
            output.getvalue(),
        )

    def test_report_menu_dispatches_monthly_summary(self):
        with patch(
            "expense_tracker.cli.report_menu.get_choice_input",
            side_effect=[
                "Monthly financial summary",
                "Return to main menu",
            ],
        ), patch(
            "expense_tracker.cli.report_menu.monthly_summary_menu",
        ) as monthly_mock:

            output = StringIO()

            with redirect_stdout(output):
                report_menu()

        monthly_mock.assert_called_once_with()
        self.assertIn("Returning to main menu...", output.getvalue())

    def test_report_menu_returns_to_main_menu(self):
        with patch(
            "expense_tracker.cli.report_menu.get_choice_input",
            return_value="Return to main menu",
        ):

            output = StringIO()

            with redirect_stdout(output):
                report_menu()

        self.assertIn("Returning to main menu...", output.getvalue())


if __name__ == "__main__":
    unittest.main()
