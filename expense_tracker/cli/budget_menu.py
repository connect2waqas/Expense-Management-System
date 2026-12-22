
from expense_tracker.cli.input_helpers import (
    get_amount_input,
    get_choice_input,
    get_integer_input,
    get_yes_no_input,
)

from expense_tracker.services.budget_service import (
    add_budget,
    get_budgets,
    get_budget_by_id,
    update_budget,
    delete_budget,
    get_budget_summary,
)

from expense_tracker.utils.constants import EXPENSE_CATEGORIES


def display_budget(budget):
    """Display details of a single budget."""

    print("\n" + "-" * 50)
    print(f"Budget ID   : {budget.budget_id}")
    print(f"Budget Type : {budget.budget_type}")
    print(f"Amount      : PKR {budget.amount}")
    print(f"Month       : {budget.month}")
    print(f"Year        : {budget.year}")
    print(f"Category    : {budget.category or 'Overall'}")
    print("-" * 50)


def display_budgets(budgets):
    """Display all available budgets."""

    if not budgets:
        print("\nNo budgets found.")
        return

    print("\n========== BUDGET RECORDS ==========")

    for budget in budgets:
        display_budget(budget)

    print(f"\nTotal budgets: {len(budgets)}")


def add_budget_menu():
    """Create an overall or category-specific budget."""

    print("\n========== ADD BUDGET ==========")

    try:
        budget_type = get_choice_input(
            "Select budget type: ",
            ("overall", "category"),
        )

        amount = get_amount_input(
            "Enter budget amount (PKR): "
        )

        month = get_integer_input(
            "Enter month (1-12): ",
            minimum=1,
            maximum=12,
        )

        year = get_integer_input(
            "Enter year (YYYY): ",
            minimum=1000,
            maximum=9999,
        )

        category = None

        if budget_type == "category":
            category = get_choice_input(
                "Select expense category: ",
                EXPENSE_CATEGORIES,
            )

        budget = add_budget(
            budget_type=budget_type,
            amount=amount,
            month=month,
            year=year,
            category=category,
        )

        print("\nBudget created successfully!")
        display_budget(budget)

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to create budget: {error}")


def view_budgets_menu():
    """Retrieve and display all budgets."""

    print("\n========== VIEW BUDGETS ==========")

    try:
        budgets = get_budgets()
        display_budgets(budgets)

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to retrieve budgets: {error}")


def view_budget_summary_menu():
    """Display spending information for a selected budget."""

    print("\n========== BUDGET SUMMARY ==========")

    try:
        budget_id = get_integer_input(
            "Enter budget ID: ",
            minimum=1,
        )

        budget = get_budget_by_id(budget_id)

        if budget is None:
            print("\nBudget not found.")
            return

        summary = get_budget_summary(budget_id)

        if summary is None:
            print("\nBudget summary is unavailable.")
            return

        print("\n========== BUDGET SUMMARY ==========")
        print(f"Budget ID       : {summary['budget_id']}")
        print(f"Budget Type     : {summary['budget_type']}")
        print(f"Category        : {summary['category'] or 'Overall'}")
        print(f"Period          : {budget.month}/{budget.year}")
        print(f"Budget Amount   : PKR {summary['budget_amount']}")
        print(f"Total Spending  : PKR {summary['total_spending']}")
        print(f"Remaining       : PKR {summary['remaining_budget']}")

        if summary["remaining_budget"] < 0:
            print("\nStatus: Budget exceeded.")

        elif summary["budget_limit_reached"]:
            print("\nStatus: Budget limit reached.")

        else:
            print("\nStatus: Within budget.")

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to retrieve budget summary: {error}")


def update_budget_menu():
    """Update the amount of an existing budget."""

    print("\n========== UPDATE BUDGET ==========")

    try:
        budget_id = get_integer_input(
            "Enter budget ID: ",
            minimum=1,
        )

        budget = get_budget_by_id(budget_id)

        if budget is None:
            print("\nBudget not found.")
            return

        print("\nCurrent budget:")
        display_budget(budget)

        new_amount = get_amount_input(
            "Enter new budget amount (PKR): "
        )

        updated_budget = update_budget(
            budget_id=budget_id,
            amount=new_amount,
        )

        if updated_budget is None:
            print("\nBudget could not be updated.")
        else:
            print("\nBudget updated successfully!")
            display_budget(updated_budget)

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to update budget: {error}")


def delete_budget_menu():
    """Delete an existing budget after confirmation."""

    print("\n========== DELETE BUDGET ==========")

    try:
        budget_id = get_integer_input(
            "Enter budget ID: ",
            minimum=1,
        )

        budget = get_budget_by_id(budget_id)

        if budget is None:
            print("\nBudget not found.")
            return

        print("\nBudget selected for deletion:")
        display_budget(budget)

        confirmation = get_yes_no_input(
            "Are you sure you want to delete this budget? (yes/no): "
        )

        if not confirmation:
            print("\nBudget deletion cancelled.")
            return

        deleted = delete_budget(budget_id)

        if deleted:
            print("\nBudget deleted successfully!")
        else:
            print("\nBudget could not be deleted.")

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to delete budget: {error}")


def budget_menu():
    """Display budget operations until returning to the main menu."""

    while True:
        print("\n========== BUDGET MANAGEMENT ==========")

        choice = get_choice_input(
            "Select an option: ",
            (
                "Add budget",
                "View budgets",
                "View budget summary",
                "Update budget",
                "Delete budget",
                "Return to main menu",
            ),
        )

        if choice == "Add budget":
            add_budget_menu()

        elif choice == "View budgets":
            view_budgets_menu()

        elif choice == "View budget summary":
            view_budget_summary_menu()

        elif choice == "Update budget":
            update_budget_menu()

        elif choice == "Delete budget":
            delete_budget_menu()

        elif choice == "Return to main menu":
            print("\nReturning to main menu...")
            break
