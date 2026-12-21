import unittest


from decimal import Decimal
from unittest.mock import patch

from expense_tracker.models.transaction import Transaction
from expense_tracker.services.reporting_service import (
    get_total_income,
    get_total_expenses,
    get_net_balance,
    get_monthly_summary,
    get_category_summary,
    get_highest_spending_category,
    get_transaction_counts
)


class TestReportingService(unittest.TestCase):

    # Tests for get_total_income()

    def test_get_total_income_calculates_income(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="income",
                amount=Decimal("50000.00"),
                category="Salary",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="income",
                amount=Decimal("10000.00"),
                category="Freelancing",
                date="2026-12-10"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="expense",
                amount=Decimal("5000.00"),
                category="Food",
                date="2026-12-15"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_total_income()

        self.assertEqual(result, Decimal("60000.00"))

    def test_get_total_income_filters_by_date_range(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="income",
                amount=Decimal("10000.00"),
                category="Salary",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="income",
                amount=Decimal("20000.00"),
                category="Freelancing",
                date="2026-12-15"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="income",
                amount=Decimal("30000.00"),
                category="Salary",
                date="2026-12-31"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_total_income(
                start_date="2026-12-01",
                end_date="2026-12-15"
            )

        self.assertEqual(result, Decimal("30000.00"))

    def test_get_total_income_returns_zero_when_no_transactions(self):
        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=[]
        ):
            result = get_total_income()

        self.assertEqual(result, Decimal("0.00"))

    # Tests for get_total_expenses()

    def test_get_total_expenses_calculates_expenses(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("3000.00"),
                category="Transport",
                date="2026-12-10"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="income",
                amount=Decimal("50000.00"),
                category="Salary",
                date="2026-12-15"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_total_expenses()

        self.assertEqual(result, Decimal("5000.00"))

    def test_get_total_expenses_filters_by_date_range(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("1000.00"),
                category="Food",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-15"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="expense",
                amount=Decimal("3000.00"),
                category="Transport",
                date="2026-12-25"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_total_expenses(
                start_date="2026-12-10",
                end_date="2026-12-20"
            )

        self.assertEqual(result, Decimal("2000.00"))

    # Tests for get_net_balance()

    def test_get_net_balance_calculates_income_minus_expenses(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="income",
                amount=Decimal("50000.00"),
                category="Salary",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("15000.00"),
                category="Food",
                date="2026-12-10"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_net_balance()

        self.assertEqual(result, Decimal("35000.00"))

    def test_get_net_balance_returns_negative_when_expenses_exceed_income(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="income",
                amount=Decimal("10000.00"),
                category="Salary",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("15000.00"),
                category="Food",
                date="2026-12-10"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_net_balance()

        self.assertEqual(result, Decimal("-5000.00"))

    # Tests for get_monthly_summary()

    def test_get_monthly_summary_calculates_all_financial_totals(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="income",
                amount=Decimal("50000.00"),
                category="Salary",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("5000.00"),
                category="Food",
                date="2026-12-05"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="expense",
                amount=Decimal("3000.00"),
                category="Transport",
                date="2026-12-10"
            ),
            Transaction(
                transaction_id=4,
                transaction_type="income",
                amount=Decimal("10000.00"),
                category="Freelancing",
                date="2026-12-15"
            ),
            Transaction(
                transaction_id=5,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-11-20"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            summary = get_monthly_summary(month=12, year=2026)

        self.assertEqual(summary["month"], 12)
        self.assertEqual(summary["year"], 2026)
        self.assertEqual(summary["total_income"], Decimal("60000.00"))
        self.assertEqual(summary["total_expenses"], Decimal("8000.00"))
        self.assertEqual(summary["net_balance"], Decimal("52000.00"))
        self.assertEqual(summary["income_transaction_count"], 2)
        self.assertEqual(summary["expense_transaction_count"], 2)
        self.assertEqual(summary["total_transaction_count"], 4)
        self.assertEqual(
            summary["highest_spending_category"],
            "Food"
        )

        self.assertEqual(
            summary["category_summary"]["Food"],
            Decimal("5000.00")
        )

        self.assertEqual(
            summary["category_summary"]["Transport"],
            Decimal("3000.00")
        )

    def test_get_monthly_summary_returns_zero_totals_when_no_transactions(self):
        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=[]
        ):
            summary = get_monthly_summary(month=12, year=2026)

        self.assertEqual(summary["total_income"], Decimal("0.00"))
        self.assertEqual(summary["total_expenses"], Decimal("0.00"))
        self.assertEqual(summary["net_balance"], Decimal("0.00"))
        self.assertEqual(summary["total_transaction_count"], 0)
        self.assertIsNone(summary["highest_spending_category"])

    def test_get_monthly_summary_rejects_invalid_month(self):
        with self.assertRaises(ValueError):
            get_monthly_summary(month=13, year=2026)

    def test_get_monthly_summary_rejects_non_integer_month(self):
        with self.assertRaises(TypeError):
            get_monthly_summary(month="12", year=2026)

    def test_get_monthly_summary_rejects_invalid_year(self):
        with self.assertRaises(ValueError):
            get_monthly_summary(month=12, year=999)

    def test_get_monthly_summary_rejects_non_integer_year(self):
        with self.assertRaises(TypeError):
            get_monthly_summary(month=12, year="2026")

    # Tests for get_category_summary()

    def test_get_category_summary_calculates_expenses_by_category(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("3000.00"),
                category="Food",
                date="2026-12-10"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="expense",
                amount=Decimal("4000.00"),
                category="Transport",
                date="2026-12-15"
            ),
            Transaction(
                transaction_id=4,
                transaction_type="income",
                amount=Decimal("50000.00"),
                category="Salary",
                date="2026-12-20"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_category_summary()

        self.assertEqual(result["Food"], Decimal("5000.00"))
        self.assertEqual(result["Transport"], Decimal("4000.00"))
        self.assertEqual(result["Shopping"], Decimal("0.00"))

    def test_get_category_summary_filters_by_date_range(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("1000.00"),
                category="Food",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-15"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="expense",
                amount=Decimal("3000.00"),
                category="Food",
                date="2026-12-25"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_category_summary(
                start_date="2026-12-10",
                end_date="2026-12-20"
            )

        self.assertEqual(result["Food"], Decimal("2000.00"))

    def test_get_category_summary_returns_zero_for_all_categories_when_empty(self):
        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=[]
        ):
            result = get_category_summary()

        self.assertTrue(all(amount == Decimal("0.00") for amount in result.values()))

    # Tests for get_highest_spending_category()

    def test_get_highest_spending_category_returns_correct_category(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="expense",
                amount=Decimal("5000.00"),
                category="Food",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("8000.00"),
                category="Transport",
                date="2026-12-10"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="expense",
                amount=Decimal("3000.00"),
                category="Shopping",
                date="2026-12-15"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_highest_spending_category()

        self.assertEqual(result, "Transport")

    def test_get_highest_spending_category_returns_none_when_no_expenses(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="income",
                amount=Decimal("50000.00"),
                category="Salary",
                date="2026-12-01"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_highest_spending_category()

        self.assertIsNone(result)

    def test_get_highest_spending_category_returns_none_when_no_transactions(self):
        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=[]
        ):
            result = get_highest_spending_category()

        self.assertIsNone(result)

    # Tests for get_transaction_counts()

    def test_get_transaction_counts_returns_correct_counts(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="income",
                amount=Decimal("50000.00"),
                category="Salary",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-05"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="income",
                amount=Decimal("10000.00"),
                category="Freelancing",
                date="2026-12-10"
            ),
            Transaction(
                transaction_id=4,
                transaction_type="expense",
                amount=Decimal("3000.00"),
                category="Transport",
                date="2026-12-15"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_transaction_counts()

        self.assertEqual(result["income_transaction_count"], 2)
        self.assertEqual(result["expense_transaction_count"], 2)
        self.assertEqual(result["total_transaction_count"], 4)

    def test_get_transaction_counts_filters_by_date_range(self):
        transactions = [
            Transaction(
                transaction_id=1,
                transaction_type="income",
                amount=Decimal("10000.00"),
                category="Salary",
                date="2026-12-01"
            ),
            Transaction(
                transaction_id=2,
                transaction_type="expense",
                amount=Decimal("2000.00"),
                category="Food",
                date="2026-12-15"
            ),
            Transaction(
                transaction_id=3,
                transaction_type="expense",
                amount=Decimal("3000.00"),
                category="Transport",
                date="2026-12-25"
            )
        ]

        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=transactions
        ):
            result = get_transaction_counts(
                start_date="2026-12-10",
                end_date="2026-12-20"
            )

        self.assertEqual(result["income_transaction_count"], 0)
        self.assertEqual(result["expense_transaction_count"], 1)
        self.assertEqual(result["total_transaction_count"], 1)

    def test_get_transaction_counts_returns_zero_when_empty(self):
        with patch(
            "expense_tracker.services.reporting_service.load_transactions",
            return_value=[]
        ):
            result = get_transaction_counts()

        self.assertEqual(result["income_transaction_count"], 0)
        self.assertEqual(result["expense_transaction_count"], 0)
        self.assertEqual(result["total_transaction_count"], 0)

    # Tests for date range validation

    def test_reporting_rejects_missing_end_date(self):
        with self.assertRaises(ValueError):
            get_total_income(start_date="2026-12-01")

    def test_reporting_rejects_invalid_calendar_date(self):
        with self.assertRaises(ValueError):
            get_total_expenses(
                start_date="2026-02-30",
                end_date="2026-03-31"
            )

    def test_reporting_rejects_incorrect_date_format(self):
        with self.assertRaises(ValueError):
            get_total_income(
                start_date="20261201",
                end_date="20261231"
            )

    def test_reporting_rejects_start_date_after_end_date(self):
        with self.assertRaises(ValueError):
            get_net_balance(
                start_date="2026-12-31",
                end_date="2026-12-01"
            )


if __name__ == "__main__":
    unittest.main()
