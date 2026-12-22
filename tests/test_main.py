
import unittest

from io import StringIO
from contextlib import redirect_stdout
from unittest.mock import patch

from expense_tracker.main import main


class TestApplicationMain(unittest.TestCase):

    def test_main_starts_main_menu(self):

        with patch(
            "expense_tracker.main.main_menu"
        ) as menu_mock:

            output = StringIO()

            with redirect_stdout(output):
                main()

        menu_mock.assert_called_once_with()

        self.assertIn(
            "Starting Expense Management System...",
            output.getvalue(),
        )

        self.assertIn(
            "Expense Management System closed.",
            output.getvalue(),
        )

    def test_main_handles_keyboard_interrupt(self):

        with patch(
            "expense_tracker.main.main_menu",
            side_effect=KeyboardInterrupt,
        ) as menu_mock:

            output = StringIO()

            with redirect_stdout(output):
                main()

        menu_mock.assert_called_once_with()

        self.assertIn(
            "Application interrupted by user.",
            output.getvalue(),
        )

        self.assertIn(
            "Expense Management System closed.",
            output.getvalue(),
        )


if __name__ == "__main__":
    unittest.main()
