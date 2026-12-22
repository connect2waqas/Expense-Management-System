
from expense_tracker.cli.input_helpers import (
    get_choice_input,
    get_date_input,
    get_integer_input,
)

from expense_tracker.services.reporting_service import (
    get_total_income,
    get_total_expenses,
    get_net_balance,
    get_monthly_summary,
    get_category_summary,
    get_highest_spending_category,
    get_transaction_counts,
)


def get_report_date_range():
    """Collect a valid report date range."""

    start_date = get_date_input(
        "Enter start date (YYYY-MM-DD): "
    )

    end_date = get_date_input(
        "Enter end date (YYYY-MM-DD): "
    )

    return start_date, end_date


def monthly_summary_menu():
    """Display a financial summary for a selected month."""

    print("\n========== MONTHLY FINANCIAL SUMMARY ==========")

    try:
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

        summary = get_monthly_summary(month, year)

        print("\n========== MONTHLY SUMMARY ==========")
        print(f"Month                  : {summary['month']}")
        print(f"Year                   : {summary['year']}")
        print(f"Total income           : PKR {summary['total_income']}")
        print(f"Total expenses         : PKR {summary['total_expenses']}")
        print(f"Net balance            : PKR {summary['net_balance']}")
        print(
            f"Income transactions    : "
            f"{summary['income_transaction_count']}"
        )
        print(
            f"Expense transactions   : "
            f"{summary['expense_transaction_count']}"
        )
        print(
            f"Total transactions     : "
            f"{summary['total_transaction_count']}"
        )

        print("\nCategory-wise expenses:")

        for category, amount in summary["category_summary"].items():
            print(f"{category:<20}: PKR {amount}")

        print(
            "\nHighest spending category: "
            f"{summary['highest_spending_category'] or 'None'}"
        )

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to generate monthly summary: {error}")


def date_range_summary_menu():
    """Display income, expenses and balance for a date range."""

    print("\n========== DATE RANGE FINANCIAL SUMMARY ==========")

    try:
        start_date, end_date = get_report_date_range()

        total_income = get_total_income(start_date, end_date)
        total_expenses = get_total_expenses(start_date, end_date)
        net_balance = get_net_balance(start_date, end_date)

        print("\n========== FINANCIAL SUMMARY ==========")
        print(f"Start date     : {start_date}")
        print(f"End date       : {end_date}")
        print(f"Total income   : PKR {total_income}")
        print(f"Total expenses : PKR {total_expenses}")
        print(f"Net balance    : PKR {net_balance}")

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to generate financial summary: {error}")


def category_summary_menu():
    """Display expense totals for every category."""

    print("\n========== CATEGORY-WISE EXPENSE SUMMARY ==========")

    try:
        start_date, end_date = get_report_date_range()

        category_totals = get_category_summary(
            start_date,
            end_date,
        )

        print("\nCategory-wise expenses:")

        for category, amount in category_totals.items():
            print(f"{category:<20}: PKR {amount}")

        total_expenses = sum(category_totals.values())

        print("-" * 40)
        print(f"{'Total expenses':<20}: PKR {total_expenses}")

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to generate category summary: {error}")


def highest_spending_category_menu():
    """Display the highest spending category for a date range."""

    print("\n========== HIGHEST SPENDING CATEGORY ==========")

    try:
        start_date, end_date = get_report_date_range()

        category = get_highest_spending_category(
            start_date,
            end_date,
        )

        if category is None:
            print("\nNo expenses found in the selected period.")
        else:
            print(f"\nHighest spending category: {category}")

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to identify highest spending category: {error}")


def transaction_counts_menu():
    """Display income, expense and total transaction counts."""

    print("\n========== TRANSACTION COUNTS ==========")

    try:
        start_date, end_date = get_report_date_range()

        counts = get_transaction_counts(
            start_date,
            end_date,
        )

        print("\n========== TRANSACTION COUNTS ==========")
        print(
            f"Income transactions  : "
            f"{counts['income_transaction_count']}"
        )
        print(
            f"Expense transactions : "
            f"{counts['expense_transaction_count']}"
        )
        print(
            f"Total transactions   : "
            f"{counts['total_transaction_count']}"
        )

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to retrieve transaction counts: {error}")


def report_menu():
    """Display financial reporting options."""

    while True:
        print("\n========== FINANCIAL REPORTS ==========")

        choice = get_choice_input(
            "Select a report: ",
            (
                "Monthly financial summary",
                "Date range financial summary",
                "Category-wise expense summary",
                "Highest spending category",
                "Transaction counts",
                "Return to main menu",
            ),
        )

        if choice == "Monthly financial summary":
            monthly_summary_menu()

        elif choice == "Date range financial summary":
            date_range_summary_menu()

        elif choice == "Category-wise expense summary":
            category_summary_menu()

        elif choice == "Highest spending category":
            highest_spending_category_menu()

        elif choice == "Transaction counts":
            transaction_counts_menu()

        elif choice == "Return to main menu":
            print("\nReturning to main menu...")
            break
