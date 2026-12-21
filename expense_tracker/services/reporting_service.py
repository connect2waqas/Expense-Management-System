
from calendar import monthrange
from datetime import date
from decimal import Decimal

from expense_tracker.storage.transaction_storage import load_transactions
from expense_tracker.utils.constants import EXPENSE_CATEGORIES


def _get_transactions_in_date_range(
    start_date: str | None = None,
    end_date: str | None = None
) -> list:

    if (start_date is None) != (end_date is None):
        raise ValueError("Both start_date and end_date must be provided.")

    if start_date is not None:
        try:
            start = date.fromisoformat(start_date)
            end = date.fromisoformat(end_date)

        except (TypeError, ValueError) as exc:
            raise ValueError("Dates must be valid YYYY-MM-DD dates.") from exc

        if start.isoformat() != start_date or end.isoformat() != end_date:
            raise ValueError("Dates must follow YYYY-MM-DD format.")

        if start > end:
            raise ValueError("Start date cannot be after end date.")

    else:
        start = None
        end = None

    transactions = load_transactions()

    filtered_transactions = []

    for transaction in transactions:
        transaction_date = date.fromisoformat(transaction.date)

        if start is not None and transaction_date < start:
            continue

        if end is not None and transaction_date > end:
            continue

        filtered_transactions.append(transaction)

    return filtered_transactions


def _calculate_financial_totals(transactions: list) -> dict:
    total_income = Decimal("0.00")
    total_expenses = Decimal("0.00")

    income_count = 0
    expense_count = 0

    for transaction in transactions:

        if transaction.transaction_type == "income":
            total_income += transaction.amount
            income_count += 1

        elif transaction.transaction_type == "expense":
            total_expenses += transaction.amount
            expense_count += 1

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "income_transaction_count": income_count,
        "expense_transaction_count": expense_count,
        "total_transaction_count": income_count + expense_count
    }


def _calculate_category_totals(transactions: list) -> dict:
    category_totals = {
        category: Decimal("0.00")
        for category in EXPENSE_CATEGORIES
    }

    for transaction in transactions:
        if transaction.transaction_type == "expense":
            category_totals[transaction.category] += transaction.amount

    return category_totals


def _find_highest_spending_category(category_totals: dict) -> str | None:
    if not category_totals:
        return None

    highest_amount = max(category_totals.values())

    if highest_amount == Decimal("0.00"):
        return None

    for category, amount in category_totals.items():
        if amount == highest_amount:
            return category

    return None


# Functions for total income, expenses and balance

def get_total_income(
    start_date: str | None = None,
    end_date: str | None = None
) -> Decimal:

    transactions = _get_transactions_in_date_range(start_date, end_date)

    totals = _calculate_financial_totals(transactions)

    return totals["total_income"]


def get_total_expenses(
    start_date: str | None = None,
    end_date: str | None = None
) -> Decimal:

    transactions = _get_transactions_in_date_range(start_date, end_date)

    totals = _calculate_financial_totals(transactions)

    return totals["total_expenses"]


def get_net_balance(
    start_date: str | None = None,
    end_date: str | None = None
) -> Decimal:

    transactions = _get_transactions_in_date_range(start_date, end_date)

    totals = _calculate_financial_totals(transactions)

    return totals["total_income"] - totals["total_expenses"]


# Function for monthly financial summary

def get_monthly_summary(month: int, year: int) -> dict:

    if type(month) is not int:
        raise TypeError("Month must be an integer.")

    if type(year) is not int:
        raise TypeError("Year must be an integer.")

    if not 1 <= month <= 12:
        raise ValueError("Month must be between 1 and 12.")

    if not 1000 <= year <= 9999:
        raise ValueError("Year must be a valid four-digit year.")

    start_date = date(year, month, 1).isoformat()

    last_day = monthrange(year, month)[1]

    end_date = date(year, month, last_day).isoformat()

    transactions = _get_transactions_in_date_range(
        start_date,
        end_date
    )

    totals = _calculate_financial_totals(transactions)

    category_totals = _calculate_category_totals(transactions)

    highest_category = _find_highest_spending_category(category_totals)

    return {
        "month": month,
        "year": year,
        **totals,
        "net_balance": totals["total_income"] - totals["total_expenses"],
        "category_summary": category_totals,
        "highest_spending_category": highest_category
    }


# Function for expense summary by category

def get_category_summary(
    start_date: str | None = None,
    end_date: str | None = None
) -> dict:

    transactions = _get_transactions_in_date_range(
        start_date,
        end_date
    )

    return _calculate_category_totals(transactions)


# Function for highest spending category

def get_highest_spending_category(
    start_date: str | None = None,
    end_date: str | None = None
) -> str | None:

    transactions = _get_transactions_in_date_range(
        start_date,
        end_date
    )

    category_totals = _calculate_category_totals(transactions)

    return _find_highest_spending_category(category_totals)


# Function for transaction counts

def get_transaction_counts(
    start_date: str | None = None,
    end_date: str | None = None
) -> dict:

    transactions = _get_transactions_in_date_range(
        start_date,
        end_date
    )

    totals = _calculate_financial_totals(transactions)

    return {
        "income_transaction_count": totals["income_transaction_count"],
        "expense_transaction_count": totals["expense_transaction_count"],
        "total_transaction_count": totals["total_transaction_count"]
    }
