
from expense_tracker.utils.constants import (
    INCOME_CATEGORIES,
    EXPENSE_CATEGORIES,
)

from expense_tracker.cli.input_helpers import (
    get_amount_input,
    get_choice_input,
    get_date_input,
    get_integer_input,
    get_optional_input,
    get_transaction_category,
    get_yes_no_input,
)

from expense_tracker.services.transaction_service import (
    add_transaction,
    get_transactions,
    get_transaction_by_id,
    update_transaction,
    delete_transaction,
    search_transactions,
)


def display_transaction(transaction):
    """Display details of a single transaction."""

    print("\n" + "-" * 45)
    print(f"Transaction ID : {transaction.transaction_id}")
    print(f"Type           : {transaction.transaction_type}")
    print(f"Amount         : PKR {transaction.amount}")
    print(f"Category       : {transaction.category}")
    print(f"Date           : {transaction.date}")
    print(f"Description    : {transaction.description}")
    print("-" * 45)


def display_transactions(transactions):
    """Display a list of transactions."""

    if not transactions:
        print("\nNo transactions found.")
        return

    print("\n========== TRANSACTION RECORDS ==========")

    for transaction in transactions:
        display_transaction(transaction)

    print(f"\nTotal transactions: {len(transactions)}")


def add_transaction_menu(transaction_type):
    """Collect user input and create a transaction."""

    print(f"\n========== ADD {transaction_type.upper()} ==========")

    try:
        amount = get_amount_input("Enter amount (PKR): ")

        category = get_transaction_category(transaction_type)

        transaction_date = get_date_input(
            "Enter date (YYYY-MM-DD): "
        )

        description = get_optional_input(
            "Enter description (optional): "
        )

        transaction = add_transaction(
            transaction_type=transaction_type,
            amount=amount,
            category=category,
            date=transaction_date,
            description=description,
        )

        print("\nTransaction added successfully!")
        display_transaction(transaction)

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to add transaction: {error}")


def view_transactions_menu():
    """Retrieve and display all transactions."""

    print("\n========== VIEW TRANSACTIONS ==========")

    try:
        transactions = get_transactions()
        display_transactions(transactions)

    except (ValueError, TypeError, OSError) as error:
        print(f"\nUnable to retrieve transactions: {error}")


def search_transactions_menu():
    """Search transactions by ID, category, or date range."""

    print("\n========== SEARCH TRANSACTIONS ==========")

    choice = get_choice_input(
        "Select a search option: ",
        (
            "Search by transaction ID",
            "Filter by category",
            "Filter by date range",
            "Return to transaction menu",
        ),
    )

    try:
        # Search by transaction ID
        if choice == "Search by transaction ID":

            transaction_id = get_integer_input(
                "Enter transaction ID: ",
                minimum=1,
            )

            transaction = get_transaction_by_id(transaction_id)

            if transaction is None:
                print("\nTransaction not found.")
            else:
                display_transaction(transaction)

        # Filter transactions by category
        elif choice == "Filter by category":

            categories = INCOME_CATEGORIES + EXPENSE_CATEGORIES

            category = get_choice_input(
                "Select category: ",
                categories,
            )

            transactions = search_transactions(
                category=category
            )

            display_transactions(transactions)

        # Filter transactions by date range
        elif choice == "Filter by date range":

            start_date = get_date_input(
                "Enter start date (YYYY-MM-DD): "
            )

            end_date = get_date_input(
                "Enter end date (YYYY-MM-DD): "
            )

            transactions = search_transactions(
                start_date=start_date,
                end_date=end_date,
            )

            display_transactions(transactions)

        elif choice == "Return to transaction menu":
            return

    except (ValueError, TypeError, OSError) as error:
        print(f"\nError searching transactions: {error}")


def update_transaction_menu():
    """Update selected fields of an existing transaction."""

    try:
        transaction_id = get_integer_input(
            "Enter transaction ID: ",
            minimum=1,
        )

        transaction = get_transaction_by_id(transaction_id)

    except (ValueError, TypeError, OSError) as error:
        print(f"Unable to retrieve transaction: {error}")
        return

    if transaction is None:
        print("Transaction not found.")
        return

    updates = {}

    # 1. Change transaction type
    change_type = get_yes_no_input(
        "Do you want to change transaction type? (yes/no): "
    )

    if change_type:

        new_type = get_choice_input(
            "Select new transaction type: ",
            ("income", "expense"),
        )

        updates["transaction_type"] = new_type

        # Select a valid category for the new transaction type.
        updates["category"] = get_transaction_category(new_type)

    else:

        # 2. Change category
        change_category = get_yes_no_input(
            "Do you want to change category? (yes/no): "
        )

        if change_category:
            updates["category"] = get_transaction_category(
                transaction.transaction_type
            )

    # 3. Change amount
    if get_yes_no_input(
        "Do you want to change amount? (yes/no): "
    ):

        updates["amount"] = get_amount_input(
            "Enter new amount (PKR): "
        )

    # 4. Change date
    if get_yes_no_input(
        "Do you want to change date? (yes/no): "
    ):

        updates["date"] = get_date_input(
            "Enter new date (YYYY-MM-DD): "
        )

    # 5. Change description
    if get_yes_no_input(
        "Do you want to change description? (yes/no): "
    ):

        updates["description"] = get_optional_input(
            "Enter new description: "
        )

    # Do not call the service if no fields were selected.
    if not updates:
        print("No changes requested.")
        return

    try:
        updated_transaction = update_transaction(
            transaction_id=transaction_id,
            **updates
        )

        if updated_transaction is None:
            print("Transaction not found.")

        else:
            print("Transaction updated successfully!")

    except (ValueError, TypeError, OSError) as error:
        print(f"Unable to update transaction: {error}")


def delete_transaction_menu():
    """Delete a transaction after user confirmation."""

    print("\n========== DELETE TRANSACTION ==========")

    try:
        transaction_id = get_integer_input(
            "Enter transaction ID: ",
            minimum=1,
        )

        transaction = get_transaction_by_id(transaction_id)

        if transaction is None:
            print("\nTransaction not found.")
            return

        print("\nTransaction selected for deletion:")
        display_transaction(transaction)

        confirmation = get_yes_no_input(
            "Are you sure you want to delete this transaction? (y/n): "
        )

        if not confirmation:
            print("\nTransaction deletion cancelled.")
            return

        deleted = delete_transaction(transaction_id)

        if deleted:
            print("\nTransaction deleted successfully!")

        else:
            print("\nTransaction could not be deleted.")

    except (ValueError, TypeError, OSError) as error:
        print(f"\nError deleting transaction: {error}")


def transaction_menu():
    """Display transaction operations until returning to the main menu."""

    while True:

        print("\n========== TRANSACTION MANAGEMENT ==========")

        choice = get_choice_input(
            "Select an option: ",
            (
                "Add income",
                "Add expense",
                "View transactions",
                "Search transactions",
                "Update transaction",
                "Delete transaction",
                "Return to main menu",
            ),
        )

        if choice == "Add income":
            add_transaction_menu("income")

        elif choice == "Add expense":
            add_transaction_menu("expense")

        elif choice == "View transactions":
            view_transactions_menu()

        elif choice == "Search transactions":
            search_transactions_menu()

        elif choice == "Update transaction":
            update_transaction_menu()

        elif choice == "Delete transaction":
            delete_transaction_menu()

        elif choice == "Return to main menu":
            print("\nReturning to main menu...")
            break
