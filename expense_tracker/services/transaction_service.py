from decimal import Decimal


from expense_tracker.models.transaction import Transaction
from expense_tracker.storage.transaction_storage import (
    load_transactions,
    save_transactions
)

from datetime import date

from expense_tracker.utils.constants import (
    INCOME_CATEGORIES,
    EXPENSE_CATEGORIES
)

def add_transaction(
    transaction_type: str,
    amount: Decimal,
    category: str,
    date: str,
    description: str = ""
) -> Transaction:

    transactions = load_transactions()

    if transactions:
        transaction_id = max(
            transaction.transaction_id for transaction in transactions
        ) + 1
    else:
        transaction_id = 1

    transaction = Transaction(
        transaction_id=transaction_id,
        transaction_type=transaction_type,
        amount=amount,
        category=category,
        date=date,
        description=description
    )

    transactions.append(transaction)

    save_transactions(transactions)

    return transaction

def get_transactions() -> list[Transaction]:
    return load_transactions()

def get_transaction_by_id(transaction_id: int) -> Transaction | None:
    transactions = load_transactions()

    for transaction in transactions:
        if transaction.transaction_id == transaction_id:
            return transaction

    return None

def update_transaction(
    transaction_id: int,
    transaction_type: str | None = None,
    amount: Decimal | None = None,
    category: str | None = None,
    date: str | None = None,
    description: str | None = None
) -> Transaction | None:

    transactions = load_transactions()

    for index, transaction in enumerate(transactions):
        if transaction.transaction_id == transaction_id:

            updated_transaction = Transaction(
                transaction_id=transaction.transaction_id,
                transaction_type=(
                    transaction.transaction_type
                    if transaction_type is None
                    else transaction_type
                ),
                amount=(
                    transaction.amount
                    if amount is None
                    else amount
                ),
                category=(
                    transaction.category
                    if category is None
                    else category
                ),
                date=(
                    transaction.date
                    if date is None
                    else date
                ),
                description=(
                    transaction.description
                    if description is None
                    else description
                )
            )

            transactions[index] = updated_transaction

            save_transactions(transactions)

            return updated_transaction

    return None

def delete_transaction(transaction_id: int) -> bool:
    transactions = load_transactions()

    for index, transaction in enumerate(transactions):
        if transaction.transaction_id == transaction_id:
            del transactions[index]

            save_transactions(transactions)

            return True

    return False

def search_transactions(
    category: str | None = None,
    start_date: str | None = None,
    end_date: str | None = None
) -> list[Transaction]:

    if category is not None:
        if not isinstance(category, str):
            raise TypeError("Category must be a string.")

        if category not in INCOME_CATEGORIES and category not in EXPENSE_CATEGORIES:
            raise ValueError("Invalid transaction category.")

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

        if category is not None:
            if transaction.category != category:
                continue

        transaction_date = date.fromisoformat(transaction.date)

        if start is not None and transaction_date < start:
            continue

        if end is not None and transaction_date > end:
            continue

        filtered_transactions.append(transaction)

    return filtered_transactions

