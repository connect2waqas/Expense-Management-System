from decimal import Decimal

from expense_tracker.models.budget import Budget
from expense_tracker.utils.paths import get_budget_file
from expense_tracker.storage.json_file import (
    read_json_file,
    write_json_file
)

def budget_to_dict(budget: Budget) -> dict:
    return {
        "budget_id": budget.budget_id,
        "budget_type": budget.budget_type,
        "amount": str(budget.amount),
        "month": budget.month,
        "year": budget.year,
        "category": budget.category
    }

def dict_to_budget(data: dict) -> Budget:
    return Budget(
        budget_id=data["budget_id"],
        budget_type=data["budget_type"],
        amount=Decimal(data["amount"]),
        month=data["month"],
        year=data["year"],
        category=data["category"]
    )

def load_budgets() -> list[Budget]:
    data = read_json_file(get_budget_file())

    budgets = []

    for record in data:
        budget = dict_to_budget(record)
        budgets.append(budget)

    return budgets

def save_budgets(budgets: list[Budget]) -> None:
    data = []

    for budget in budgets:
        record = budget_to_dict(budget)
        data.append(record)

    write_json_file(get_budget_file(), data)
    