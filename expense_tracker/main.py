
from expense_tracker.cli.main_menu import main_menu


def main():
    """Initialize and launch the Expense Management System."""

    print("\nStarting Expense Management System...")

    try:
        main_menu()

    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")

    finally:
        print("\nExpense Management System closed.")


if __name__ == "__main__":
    main()
