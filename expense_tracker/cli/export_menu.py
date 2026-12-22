
from expense_tracker.cli.input_helpers import (
    get_choice_input,
    get_non_empty_input,
)

from expense_tracker.services.csv_export_service import (
    export_transactions_to_csv,
)


def export_transactions_menu():
    """Export transactions to a CSV file."""

    print("\n========== EXPORT TRANSACTIONS ==========")

    try:
        destination_path = get_non_empty_input(
            "Enter destination CSV file path: "
        )

        exported_file = export_transactions_to_csv(
            destination_path
        )

        print("\nTransactions exported successfully!")
        print(f"Export location: {exported_file}")

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to export transactions: {error}")


def export_menu():
    """Display CSV export options."""

    while True:
        print("\n========== DATA EXPORT ==========")

        choice = get_choice_input(
            "Select an option: ",
            (
                "Export transactions to CSV",
                "Return to main menu",
            ),
        )

        if choice == "Export transactions to CSV":
            export_transactions_menu()

        elif choice == "Return to main menu":
            print("\nReturning to main menu...")
            break
