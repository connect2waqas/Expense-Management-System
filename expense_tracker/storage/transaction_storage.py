from decimal import Decimal

from expense_tracker.models.transaction import Transaction
from expense_tracker.utils.paths import get_transaction_file
from expense_tracker.storage.json_file import (read_json_file,write_json_file)

def transaction_to_dict(transaction: Transaction) -> dict:
    return {
        "transaction_id": transaction.transaction_id,
        "transaction_type": transaction.transaction_type,
        "amount": str(transaction.amount),
        "category": transaction.category,
        "date": transaction.date,
        "description": transaction.description
    }

def dict_to_transaction(data: dict) -> Transaction:
    return Transaction(
        transaction_id=data["transaction_id"],
        transaction_type=data["transaction_type"],
        amount=Decimal(data["amount"]),
        category=data["category"],
        date=data["date"],
        description=data["description"]
    )

def load_transactions() -> list[Transaction]:
    data = read_json_file(get_transaction_file())

    transactions = []

    for record in data:
        transaction = dict_to_transaction(record)
        transactions.append(transaction)

    return transactions

def save_transactions(transactions: list[Transaction]) -> None:
    data = []

    for transaction in transactions:
        record = transaction_to_dict(transaction)
        data.append(record)

    write_json_file(get_transaction_file(), data)

