
from expense_tracker.cli.input_helpers import (
    get_amount_input,
    get_choice_input,
    get_date_input,
    get_integer_input,
    get_optional_input,
    get_transaction_category,
    get_yes_no_input
)

from expense_tracker.services.transaction_service import (
    add_transaction,
    get_transactions,
    get_transaction_by_id,
    update_transaction,
    delete_transaction,
    search_transactions
)

from expense_tracker.utils.constants import (
    INCOME_CATEGORIES,
    EXPENSE_CATEGORIES
)


def display_transaction(transaction):
    print("\n" + "-" * 55)
    print(f"Transaction ID : {transaction.transaction_id}")
    print(f"Type           : {transaction.transaction_type}")
    print(f"Amount         : PKR {transaction.amount}")
    print(f"Category       : {transaction.category}")
    print(f"Date           : {transaction.date}")
    print(f"Description    : {transaction.description}")
    print("-" * 55)


def display_transactions(transactions):
    if not transactions:
        print("\nNo transactions found.")
        return

    print("\n" + "=" * 75)
    print("                      TRANSACTION RECORDS")
    print("=" * 75)

    for transaction in transactions:
        display_transaction(transaction)

    print(f"\nTotal transactions: {len(transactions)}")


def add_transaction_menu(transaction_type: str):

    print(f"\n--- ADD {transaction_type.upper()} ---")

    amount = get_amount_input("Enter amount (PKR): ")

    category = get_transaction_category(transaction_type)

    transaction_date = get_date_input(
        "Enter date (YYYY-MM-DD): "
    )

    description = get_optional_input(
        "Enter description (optional): "
    )

    try:
        transaction = add_transaction(
            transaction_type=transaction_type,
            amount=amount,
            category=category,
            date=transaction_date,
            description=description
        )

        print("\nTransaction added successfully!")
        display_transaction(transaction)

    except (ValueError, TypeError, OSError) as exc:
        print(f"\nUnable to add transaction: {exc}")


def view_transactions_menu():

    print("\n--- ALL TRANSACTIONS ---")

    try:
        transactions = get_transactions()
        display_transactions(transactions)

    except (ValueError, TypeError, OSError) as exc:
        print(f"\nUnable to retrieve transactions: {exc}")


def search_transactions_menu():

    print("\n--- SEARCH TRANSACTIONS ---")

    choices = (
        "Search by transaction ID",
        "Filter by category",
        "Filter by date range",
        "Return to transaction menu"
    )

    choice = get_choice_input(
        "Select search method: ",
        choices
    )

    try:
        if choice == "Search by transaction ID":

            transaction_id = get_integer_input(
                "Enter transaction ID: ",
                minimum=1
            )

            transaction = get_transaction_by_id(transaction_id)

            if transaction is None:
                print("\nTransaction not found.")
            else:
                display_transaction(transaction)

        elif choice == "Filter by category":

            categories = tuple(
                dict.fromkeys(INCOME_CATEGORIES + EXPENSE_CATEGORIES)
            )

            category = get_choice_input(
                "Select category: ",
                categories
            )

            transactions = search_transactions(
                category=category
            )

            display_transactions(transactions)

        elif choice == "Filter by date range":

            start_date = get_date_input(
                "Enter start date (YYYY-MM-DD): "
            )

            end_date = get_date_input(
                "Enter end date (YYYY-MM-DD): "
            )

            transactions = search_transactions(
                start_date=start_date,
                end_date=end_date
            )

            display_transactions(transactions)

    except (ValueError, TypeError, OSError) as exc:
        print(f"\nUnable to search transactions: {exc}")


def update_transaction_menu():

    print("\n--- UPDATE TRANSACTION ---")

    transaction_id = get_integer_input(
        "Enter transaction ID: ",
        minimum=1
    )

    try:
        existing_transaction = get_transaction_by_id(
            transaction_id
        )

        if existing_transaction is None:
            print("\nTransaction not found.")
            return

        print("\nCurrent transaction:")
        display_transaction(existing_transaction)

        updates = {}

        new_type = existing_transaction.transaction_type
        category_updated = False

        if get_yes_no_input("Change transaction type? (yes/no): "):

            new_type = get_choice_input(
                "Select new transaction type: ",
                ("income", "expense")
            )

            if new_type != existing_transaction.transaction_type:
                updates["transaction_type"] = new_type

                updates["category"] = get_transaction_category(
                    new_type
                )

                category_updated = True

        if not category_updated and get_yes_no_input(
            "Change transaction category? (yes/no): "
        ):

            updates["category"] = get_transaction_category(new_type)

        if get_yes_no_input("Change transaction amount? (yes/no): "):

            updates["amount"] = get_amount_input(
                "Enter new amount (PKR): "
            )

        if get_yes_no_input("Change transaction date? (yes/no): "):

            updates["date"] = get_date_input(
                "Enter new date (YYYY-MM-DD): "
            )

        if get_yes_no_input("Change description? (yes/no): "):

            updates["description"] = get_optional_input(
                "Enter new description (leave empty to clear): "
            )

        if not updates:
            print("\nNo changes requested.")
            return

        updated_transaction = update_transaction(
            transaction_id=transaction_id,
            **updates
        )

        if updated_transaction is not None:
            print("\nTransaction updated successfully!")
            display_transaction(updated_transaction)
        else:
            print("\nTransaction could not be found.")

    except (ValueError, TypeError, OSError) as exc:
        print(f"\nUnable to update transaction: {exc}")


def delete_transaction_menu():

    print("\n--- DELETE TRANSACTION ---")

    transaction_id = get_integer_input(
        "Enter transaction ID: ",
        minimum=1
    )

    try:
        transaction = get_transaction_by_id(transaction_id)

        if transaction is None:
            print("\nTransaction not found.")
            return

        print("\nTransaction selected for deletion:")
        display_transaction(transaction)

        confirmation = get_yes_no_input(
            "Are you sure you want to delete this transaction? (yes/no): "
        )

        if not confirmation:
            print("\nTransaction deletion cancelled.")
            return

        deleted = delete_transaction(transaction_id)

        if deleted:
            print("\nTransaction deleted successfully!")
        else:
            print("\nTransaction could not be deleted.")

    except (ValueError, TypeError, OSError) as exc:
        print(f"\nUnable to delete transaction: {exc}")


def transaction_menu():

    while True:

        print("\n" + "=" * 45)
        print("          TRANSACTION MANAGEMENT")
        print("=" * 45)

        choices = (
            "Add income",
            "Add expense",
            "View all transactions",
            "Search transactions",
            "Update transaction",
            "Delete transaction",
            "Return to main menu"
        )

        choice = get_choice_input(
            "Select an option: ",
            choices
        )

        if choice == "Add income":
            add_transaction_menu("income")

        elif choice == "Add expense":
            add_transaction_menu("expense")

        elif choice == "View all transactions":
            view_transactions_menu()

        elif choice == "Search transactions":
            search_transactions_menu()

        elif choice == "Update transaction":
            update_transaction_menu()

        elif choice == "Delete transaction":
            delete_transaction_menu()

        elif choice == "Return to main menu":
            print("\nReturning to main menu...")
            return
