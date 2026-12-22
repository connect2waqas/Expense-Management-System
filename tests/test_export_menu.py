
import unittest

from pathlib import Path
from io import StringIO
from contextlib import redirect_stdout
from unittest.mock import patch

from expense_tracker.cli.export_menu import (
    export_transactions_menu,
    export_menu,
)


class TestExportMenu(unittest.TestCase):

    def test_export_transactions_menu_exports_successfully(self):
        exported_path = Path("transactions.csv")

        with patch(
            "expense_tracker.cli.export_menu.get_non_empty_input",
            return_value="transactions.csv",
        ), patch(
            "expense_tracker.cli.export_menu.export_transactions_to_csv",
            return_value=exported_path,
        ) as export_mock:

            output = StringIO()

            with redirect_stdout(output):
                export_transactions_menu()

        export_mock.assert_called_once_with("transactions.csv")

        self.assertIn(
            "Transactions exported successfully!",
            output.getvalue(),
        )

        self.assertIn(
            "transactions.csv",
            output.getvalue(),
        )

    def test_export_transactions_menu_handles_service_error(self):
        with patch(
            "expense_tracker.cli.export_menu.get_non_empty_input",
            return_value="transactions.csv",
        ), patch(
            "expense_tracker.cli.export_menu.export_transactions_to_csv",
            side_effect=OSError("Unable to write file"),
        ):

            output = StringIO()

            with redirect_stdout(output):
                export_transactions_menu()

        self.assertIn(
            "Unable to export transactions",
            output.getvalue(),
        )

    def test_export_transactions_menu_handles_invalid_path(self):
        with patch(
            "expense_tracker.cli.export_menu.get_non_empty_input",
            return_value="transactions.csv",
        ), patch(
            "expense_tracker.cli.export_menu.export_transactions_to_csv",
            side_effect=ValueError("Invalid destination path"),
        ):

            output = StringIO()

            with redirect_stdout(output):
                export_transactions_menu()

        self.assertIn(
            "Unable to export transactions",
            output.getvalue(),
        )

    def test_export_menu_dispatches_export(self):
        with patch(
            "expense_tracker.cli.export_menu.get_choice_input",
            side_effect=[
                "Export transactions to CSV",
                "Return to main menu",
            ],
        ), patch(
            "expense_tracker.cli.export_menu.export_transactions_menu",
        ) as export_mock:

            output = StringIO()

            with redirect_stdout(output):
                export_menu()

        export_mock.assert_called_once_with()

        self.assertIn(
            "Returning to main menu...",
            output.getvalue(),
        )

    def test_export_menu_returns_to_main_menu(self):
        with patch(
            "expense_tracker.cli.export_menu.get_choice_input",
            return_value="Return to main menu",
        ):

            output = StringIO()

            with redirect_stdout(output):
                export_menu()

        self.assertIn(
            "Returning to main menu...",
            output.getvalue(),
        )


if __name__ == "__main__":
    unittest.main()
