import unittest
from decimal import Decimal

from expense_tracker.models.budget import Budget


class TestBudget(unittest.TestCase):

    # Budget ID validation

    def test_budget_accepts_valid_id(self):
        budget = Budget(1, "overall", Decimal("50000.00"), 12, 2026)
        self.assertEqual(1, budget.budget_id)

    def test_budget_rejects_zero_id(self):
        with self.assertRaises(ValueError):
            Budget(0, "overall", Decimal("50000.00"), 12, 2026)

    def test_budget_rejects_negative_id(self):
        with self.assertRaises(ValueError):
            Budget(-1, "overall", Decimal("50000.00"), 12, 2026)

    def test_budget_rejects_float_id(self):
        with self.assertRaises(TypeError):
            Budget(1.5, "overall", Decimal("50000.00"), 12, 2026)

    def test_budget_rejects_string_id(self):
        with self.assertRaises(TypeError):
            Budget("10", "overall", Decimal("50000.00"), 12, 2026)

    def test_budget_rejects_boolean_id(self):
        with self.assertRaises(TypeError):
            Budget(True, "overall", Decimal("50000.00"), 12, 2026)

    # Budget type validation

    def test_budget_accepts_overall_type(self):
        budget = Budget(1, "overall", Decimal("50000.00"), 12, 2026)
        self.assertEqual("overall", budget.budget_type)

    def test_budget_accepts_category_type(self):
        budget = Budget(1, "category", Decimal("15000.00"), 12, 2026, "Food")
        self.assertEqual("category", budget.budget_type)

    def test_budget_rejects_unsupported_type(self):
        with self.assertRaises(ValueError):
            Budget(1, "monthly", Decimal("50000.00"), 12, 2026)

    def test_budget_rejects_non_string_type(self):
        with self.assertRaises(TypeError):
            Budget(1, 123, Decimal("50000.00"), 12, 2026)

    # Amount validation

    def test_budget_accepts_valid_decimal_amount(self):
        budget = Budget(1, "overall", Decimal("15000.50"), 12, 2026)
        self.assertEqual(Decimal("15000.50"), budget.amount)
        self.assertIsInstance(budget.amount, Decimal)

    def test_budget_rejects_non_decimal_amount(self):
        with self.assertRaises(TypeError):
            Budget(1, "overall", "50000.00", 12, 2026)

    def test_budget_rejects_zero_amount(self):
        with self.assertRaises(ValueError):
            Budget(1, "overall", Decimal("0"), 12, 2026)

    def test_budget_rejects_negative_amount(self):
        with self.assertRaises(ValueError):
            Budget(1, "overall", Decimal("-500"), 12, 2026)

    def test_budget_rejects_non_finite_amount(self):
        with self.assertRaises(ValueError):
            Budget(1, "overall", Decimal("Infinity"), 12, 2026)

    def test_budget_rejects_more_than_two_decimal_places(self):
        with self.assertRaises(ValueError):
            Budget(1, "overall", Decimal("50000.555"), 12, 2026)

    # Month validation

    def test_budget_accepts_valid_month(self):
        budget = Budget(1, "overall", Decimal("50000.00"), 12, 2026)
        self.assertEqual(12, budget.month)

    def test_budget_rejects_zero_month(self):
        with self.assertRaises(ValueError):
            Budget(1, "overall", Decimal("50000.00"), 0, 2026)

    def test_budget_rejects_month_greater_than_twelve(self):
        with self.assertRaises(ValueError):
            Budget(1, "overall", Decimal("50000.00"), 13, 2026)

    def test_budget_rejects_float_month(self):
        with self.assertRaises(TypeError):
            Budget(1, "overall", Decimal("50000.00"), 1.5, 2026)

    def test_budget_rejects_string_month(self):
        with self.assertRaises(TypeError):
            Budget(1, "overall", Decimal("50000.00"), "12", 2026)

    def test_budget_rejects_boolean_month(self):
        with self.assertRaises(TypeError):
            Budget(1, "overall", Decimal("50000.00"), True, 2026)

    # Year validation

    def test_budget_accepts_valid_year(self):
        budget = Budget(1, "overall", Decimal("50000.00"), 12, 2026)
        self.assertEqual(2026, budget.year)

    def test_budget_rejects_year_less_than_four_digits(self):
        with self.assertRaises(ValueError):
            Budget(1, "overall", Decimal("50000.00"), 12, 999)

    def test_budget_rejects_year_greater_than_four_digits(self):
        with self.assertRaises(ValueError):
            Budget(1, "overall", Decimal("50000.00"), 12, 10000)

    def test_budget_rejects_float_year(self):
        with self.assertRaises(TypeError):
            Budget(1, "overall", Decimal("50000.00"), 12, 2026.5)

    def test_budget_rejects_string_year(self):
        with self.assertRaises(TypeError):
            Budget(1, "overall", Decimal("50000.00"), 12, "2026")

    def test_budget_rejects_boolean_year(self):
        with self.assertRaises(TypeError):
            Budget(1, "overall", Decimal("50000.00"), 12, True)

    # Category validation

    def test_budget_accepts_overall_budget_without_category(self):
        budget = Budget(1, "overall", Decimal("50000.00"), 12, 2026)
        self.assertIsNone(budget.category)

    def test_budget_rejects_category_for_overall_budget(self):
        with self.assertRaises(ValueError):
            Budget(1, "overall", Decimal("50000.00"), 12, 2026, "Food")

    def test_budget_accepts_valid_expense_category(self):
        budget = Budget(1, "category", Decimal("15000.00"), 12, 2026, "Food")
        self.assertEqual("Food", budget.category)

    def test_budget_rejects_missing_category(self):
        with self.assertRaises(ValueError):
            Budget(1, "category", Decimal("15000.00"), 12, 2026)

    def test_budget_rejects_unknown_category(self):
        with self.assertRaises(ValueError):
            Budget(1, "category", Decimal("15000.00"), 12, 2026, "Gaming")

    def test_budget_rejects_income_category(self):
        with self.assertRaises(ValueError):
            Budget(1, "category", Decimal("15000.00"), 12, 2026, "Salary")

    def test_budget_rejects_non_string_category(self):
        with self.assertRaises(TypeError):
            Budget(1, "category", Decimal("15000.00"), 12, 2026, 123)