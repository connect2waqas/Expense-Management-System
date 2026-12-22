
from expense_tracker.cli.transaction_menu import transaction_menu
from expense_tracker.cli.budget_menu import budget_menu
from expense_tracker.cli.report_menu import report_menu
from expense_tracker.cli.export_menu import export_menu
from expense_tracker.cli.input_helpers import get_choice_input


def main_menu():
    """Display the application's main navigation menu."""

    while True:
        print("\n" + "=" * 50)
        print("       EXPENSE AND BUDGET MANAGEMENT SYSTEM")
        print("=" * 50)

        choice = get_choice_input(
            "Select an option: ",
            (
                "Transaction management",
                "Budget management",
                "Financial reports",
                "Export transactions",
                "Exit application",
            ),
        )

        if choice == "Transaction management":
            transaction_menu()

        elif choice == "Budget management":
            budget_menu()

        elif choice == "Financial reports":
            report_menu()

        elif choice == "Export transactions":
            export_menu()

        elif choice == "Exit application":
            print("\nThank you for using Expense Management System!")
            break


if __name__ == "__main__":
    main_menu()
