
import unittest

from decimal import Decimal
from unittest.mock import patch

from expense_tracker.cli.input_helpers import (
    get_non_empty_input,
    get_optional_input,
    get_amount_input,
    get_integer_input,
    get_date_input,
    get_choice_input,
    get_yes_no_input,
    get_transaction_category
)


class TestInputHelpers(unittest.TestCase):

    # Tests for get_non_empty_input()

    def test_get_non_empty_input_returns_stripped_value(self):
        with patch("builtins.input", return_value="  Waqas  "):
            result = get_non_empty_input("Enter name: ")

        self.assertEqual(result, "Waqas")

    def test_get_non_empty_input_rejects_empty_input(self):
        with patch(
            "builtins.input",
            side_effect=["", "   ", "Waqas"]
        ):
            result = get_non_empty_input("Enter name: ")

        self.assertEqual(result, "Waqas")

    # Tests for get_optional_input()

    def test_get_optional_input_returns_stripped_value(self):
        with patch("builtins.input", return_value="  Lunch  "):
            result = get_optional_input("Enter description: ")

        self.assertEqual(result, "Lunch")

    def test_get_optional_input_accepts_empty_string(self):
        with patch("builtins.input", return_value=""):
            result = get_optional_input("Enter description: ")

        self.assertEqual(result, "")

    # Tests for get_amount_input()

    def test_get_amount_input_accepts_valid_amount(self):
        with patch("builtins.input", return_value="1500.50"):
            result = get_amount_input("Enter amount: ")

        self.assertEqual(result, Decimal("1500.50"))
        self.assertIsInstance(result, Decimal)

    def test_get_amount_input_retries_after_invalid_amount(self):
        with patch(
            "builtins.input",
            side_effect=["abc", "0", "1500.50"]
        ):
            result = get_amount_input("Enter amount: ")

        self.assertEqual(result, Decimal("1500.50"))

    # Tests for get_integer_input()

    def test_get_integer_input_accepts_valid_integer(self):
        with patch("builtins.input", return_value="5"):
            result = get_integer_input("Enter number: ")

        self.assertEqual(result, 5)
        self.assertIsInstance(result, int)

    def test_get_integer_input_rejects_invalid_integer(self):
        with patch(
            "builtins.input",
            side_effect=["abc", "5"]
        ):
            result = get_integer_input("Enter number: ")

        self.assertEqual(result, 5)

    def test_get_integer_input_enforces_minimum(self):
        with patch(
            "builtins.input",
            side_effect=["0", "5"]
        ):
            result = get_integer_input(
                "Enter month: ",
                minimum=1
            )

        self.assertEqual(result, 5)

    def test_get_integer_input_enforces_maximum(self):
        with patch(
            "builtins.input",
            side_effect=["13", "12"]
        ):
            result = get_integer_input(
                "Enter month: ",
                maximum=12
            )

        self.assertEqual(result, 12)

    def test_get_integer_input_accepts_boundary_values(self):
        with patch("builtins.input", return_value="12"):
            result = get_integer_input(
                "Enter month: ",
                minimum=1,
                maximum=12
            )

        self.assertEqual(result, 12)

    # Tests for get_date_input()

    def test_get_date_input_accepts_valid_date(self):
        with patch(
            "builtins.input",
            return_value="2026-12-22"
        ):
            result = get_date_input("Enter date: ")

        self.assertEqual(result, "2026-12-22")

    def test_get_date_input_rejects_invalid_calendar_date(self):
        with patch(
            "builtins.input",
            side_effect=["2026-02-30", "2026-12-22"]
        ):
            result = get_date_input("Enter date: ")

        self.assertEqual(result, "2026-12-22")

    def test_get_date_input_rejects_incorrect_date_format(self):
        with patch(
            "builtins.input",
            side_effect=["22-12-2026", "2026-12-22"]
        ):
            result = get_date_input("Enter date: ")

        self.assertEqual(result, "2026-12-22")

    # Tests for get_choice_input()

    def test_get_choice_input_accepts_numeric_selection(self):
        choices = ("income", "expense")

        with patch("builtins.input", return_value="2"):
            result = get_choice_input("Select option: ", choices)

        self.assertEqual(result, "expense")

    def test_get_choice_input_accepts_case_insensitive_selection(self):
        choices = ("income", "expense")

        with patch("builtins.input", return_value="ExPeNsE"):
            result = get_choice_input("Select option: ", choices)

        self.assertEqual(result, "expense")

    def test_get_choice_input_rejects_invalid_selection(self):
        choices = ("income", "expense")

        with patch(
            "builtins.input",
            side_effect=["3", "invalid", "2"]
        ):
            result = get_choice_input("Select option: ", choices)

        self.assertEqual(result, "expense")

    def test_get_choice_input_rejects_empty_choices(self):
        with self.assertRaises(ValueError):
            get_choice_input("Select option: ", ())

    # Tests for get_yes_no_input()

    def test_get_yes_no_input_accepts_yes(self):
        with patch("builtins.input", return_value="yes"):
            result = get_yes_no_input("Continue? ")

        self.assertTrue(result)

    def test_get_yes_no_input_accepts_no(self):
        with patch("builtins.input", return_value="no"):
            result = get_yes_no_input("Continue? ")

        self.assertFalse(result)

    def test_get_yes_no_input_accepts_short_yes_and_no(self):
        with patch("builtins.input", return_value="y"):
            yes_result = get_yes_no_input("Continue? ")

        with patch("builtins.input", return_value="n"):
            no_result = get_yes_no_input("Continue? ")

        self.assertTrue(yes_result)
        self.assertFalse(no_result)

    def test_get_yes_no_input_rejects_invalid_input(self):
        with patch(
            "builtins.input",
            side_effect=["maybe", "yes"]
        ):
            result = get_yes_no_input("Continue? ")

        self.assertTrue(result)

    # Tests for get_transaction_category()

    def test_get_transaction_category_returns_income_category(self):
        with patch("builtins.input", return_value="1"):
            result = get_transaction_category("income")

        self.assertEqual(result, "Salary")

    def test_get_transaction_category_returns_expense_category(self):
        with patch("builtins.input", return_value="1"):
            result = get_transaction_category("expense")

        self.assertEqual(result, "Food")

    def test_get_transaction_category_rejects_invalid_type(self):
        with self.assertRaises(ValueError):
            get_transaction_category("savings")

if __name__ == "__main__":
    unittest.main()
