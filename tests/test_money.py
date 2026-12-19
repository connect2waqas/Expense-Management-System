import unittest
from decimal import Decimal

from expense_tracker.utils.money import validate_amount, parse_amount


class TestMoney(unittest.TestCase):

    def test_validate_amount_accepts_valid_amount(self):
        amount = Decimal("1500.50")
        result = validate_amount(amount)
        self.assertEqual(amount, result)

    def test_validate_amount_rejects_invalid_type(self):
        with self.assertRaises(TypeError):
            validate_amount(500.50)

    def test_validate_amount_rejects_nan(self):
        with self.assertRaises(ValueError):
            validate_amount(Decimal("NaN"))

    def test_validate_amount_rejects_infinity(self):
        with self.assertRaises(ValueError):
            validate_amount(Decimal("Infinity"))

    def test_validate_amount_rejects_negative_infinity(self):
        with self.assertRaises(ValueError):
            validate_amount(Decimal("-Infinity"))

    def test_validate_amount_rejects_zero(self):
        with self.assertRaises(ValueError):
            validate_amount(Decimal("0"))

    def test_validate_amount_rejects_negative_values(self):
        with self.assertRaises(ValueError):
            validate_amount(Decimal("-1"))

    def test_validate_amount_rejects_more_than_two_decimal_places(self):
        with self.assertRaises(ValueError):
            validate_amount(Decimal("5000.5000"))

    def test_parse_amount_rejects_invalid_string(self):
        with self.assertRaises(ValueError):
            parse_amount("hello")

    def test_parse_amount_accepts_valid_string(self):
        value = "1500.50"
        result = parse_amount(value)
        self.assertEqual(Decimal(value), result)

    def test_parse_amount_removes_whitespaces(self):
        value = " 1500.50 "
        result = parse_amount(value)
        self.assertEqual(Decimal(value), result)

    def test_parse_amount_rejects_empty_string(self):
        with self.assertRaises(ValueError):
            parse_amount("")

    def test_parse_amount_rejects_whitespace_only(self):
        with self.assertRaises(ValueError):
            parse_amount("  ")

    def test_parse_amount_rejects_invalid_type(self):
        with self.assertRaises(TypeError):
            parse_amount(1500)

    def test_parse_amount_rejects_zero(self):
        with self.assertRaises(ValueError):
            parse_amount("0")

    def test_parse_amount_rejects_negative_amount(self):
        with self.assertRaises(ValueError):
            parse_amount("-500")

    def test_parse_amount_rejects_more_than_two_decimal_places(self):
        with self.assertRaises(ValueError):
            parse_amount("1500.5555")

    def test_parse_amount_rejects_nan(self):
        with self.assertRaises(ValueError):
            parse_amount("NaN")

    def test_parse_amount_rejects_infinity(self):
        with self.assertRaises(ValueError):
            parse_amount("Infinity")

    def test_parse_amount_rejects_negative_infinity(self):
        with self.assertRaises(ValueError):
            parse_amount("-Infinity")

    def test_parse_amount_rejects_scientific_values(self):
        with self.assertRaises(ValueError):
            parse_amount("1E+3")

    def test_parse_amount_rejects_lowercase_scientific_notation(self):
        with self.assertRaises(ValueError):
            parse_amount("1e3")