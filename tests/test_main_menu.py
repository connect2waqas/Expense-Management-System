
import unittest

from io import StringIO
from contextlib import redirect_stdout
from unittest.mock import patch

from expense_tracker.cli.main_menu import main_menu


class TestMainMenu(unittest.TestCase):

    def test_main_menu_dispatches_all_modules(self):

        with patch(
            "expense_tracker.cli.main_menu.get_choice_input",
            side_effect=[
                "Transaction management",
                "Budget management",
                "Financial reports",
                "Export transactions",
                "Exit application",
            ],
        ), patch(
            "expense_tracker.cli.main_menu.transaction_menu",
        ) as transaction_mock, patch(
            "expense_tracker.cli.main_menu.budget_menu",
        ) as budget_mock, patch(
            "expense_tracker.cli.main_menu.report_menu",
        ) as report_mock, patch(
            "expense_tracker.cli.main_menu.export_menu",
        ) as export_mock:

            output = StringIO()

            with redirect_stdout(output):
                main_menu()

        transaction_mock.assert_called_once_with()
        budget_mock.assert_called_once_with()
        report_mock.assert_called_once_with()
        export_mock.assert_called_once_with()

        self.assertIn(
            "Thank you for using Expense Management System!",
            output.getvalue(),
        )

    def test_main_menu_exits_application(self):

        with patch(
            "expense_tracker.cli.main_menu.get_choice_input",
            return_value="Exit application",
        ):

            output = StringIO()

            with redirect_stdout(output):
                main_menu()

        self.assertIn(
            "Thank you for using Expense Management System!",
            output.getvalue(),
        )


if __name__ == "__main__":
    unittest.main()
