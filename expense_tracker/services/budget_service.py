from decimal import Decimal
from datetime import date


from expense_tracker.models.budget import Budget

from expense_tracker.storage.budget_storage import (
    load_budgets,
    save_budgets
)

from expense_tracker.storage.transaction_storage import load_transactions

def add_budget(
    budget_type: str,
    amount: Decimal,
    month: int,
    year: int,
    category: str | None = None
) -> Budget:

    budgets = load_budgets()

    if budgets:
        budget_id = max(
            budget.budget_id for budget in budgets
        ) + 1
    else:
        budget_id = 1

    new_budget = Budget(
        budget_id=budget_id,
        budget_type=budget_type,
        amount=amount,
        month=month,
        year=year,
        category=category
    )
    for budget in budgets:
        if (
            budget.budget_type == new_budget.budget_type
            and budget.month == new_budget.month
            and budget.year == new_budget.year
        ):
            if budget.budget_type == "overall":
                raise ValueError(
                    "An overall budget already exists for this month and year."
                )
            if budget.category == new_budget.category:
                raise ValueError(
                    "A budget already exists for this category and period."
                )
    budgets.append(new_budget)
    save_budgets(budgets)
    return new_budget

def get_budgets() -> list[Budget]:
    return load_budgets()

def get_budget_by_id(budget_id: int) -> Budget | None:
    budgets = load_budgets()

    for budget in budgets:
        if budget.budget_id == budget_id:
            return budget

    return None

def update_budget(
    budget_id: int,
    amount: Decimal
) -> Budget | None:

    budgets = load_budgets()

    for index, budget in enumerate(budgets):
        if budget.budget_id == budget_id:

            updated_budget = Budget(
                budget_id=budget.budget_id,
                budget_type=budget.budget_type,
                amount=amount,
                month=budget.month,
                year=budget.year,
                category=budget.category
            )

            budgets[index] = updated_budget

            save_budgets(budgets)

            return updated_budget

    return None

def delete_budget(budget_id: int) -> bool:
    budgets = load_budgets()

    for index, budget in enumerate(budgets):
        if budget.budget_id == budget_id:
            del budgets[index]

            save_budgets(budgets)

            return True

    return False

def get_budget_summary(budget_id: int) -> dict | None:
    budget = get_budget_by_id(budget_id)
    if budget is None:
        return None
    transactions = load_transactions()
    total_spending = Decimal("0.00")
    for transaction in transactions:
        if transaction.transaction_type != "expense":
            continue
        transaction_date = date.fromisoformat(transaction.date)
        if (
            transaction_date.month != budget.month
            or transaction_date.year != budget.year
        ):
            continue
        if (
            budget.budget_type == "category"
            and transaction.category != budget.category
        ):
            continue

        total_spending += transaction.amount

    remaining_budget = budget.amount - total_spending

    return {
        "budget_id": budget.budget_id,
        "budget_type": budget.budget_type,
        "category": budget.category,
        "month": budget.month,
        "year": budget.year,
        "budget_amount": budget.amount,
        "total_spending": total_spending,
        "remaining_budget": remaining_budget,
        "budget_limit_reached": total_spending >= budget.amount
    }

