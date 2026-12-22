
from datetime import date

from expense_tracker.utils.money import parse_amount
from expense_tracker.utils.constants import (
    INCOME_CATEGORIES,
    EXPENSE_CATEGORIES
)


def get_non_empty_input(prompt: str) -> str:
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be empty. Please try again.")


def get_optional_input(prompt: str) -> str:
    return input(prompt).strip()


def get_amount_input(prompt: str):
    while True:
        try:
            value = input(prompt)
            return parse_amount(value)

        except (ValueError, TypeError) as exc:
            print(f"Invalid amount: {exc}")


def get_integer_input(
    prompt: str,
    minimum: int | None = None,
    maximum: int | None = None
) -> int:

    while True:
        try:
            value = int(input(prompt).strip())

            if minimum is not None and value < minimum:
                print(f"Value must be at least {minimum}.")
                continue

            if maximum is not None and value > maximum:
                print(f"Value must not exceed {maximum}.")
                continue

            return value

        except ValueError:
            print("Please enter a valid integer.")


def get_date_input(prompt: str) -> str:
    while True:
        value = input(prompt).strip()

        try:
            parsed_date = date.fromisoformat(value)

            if parsed_date.isoformat() != value:
                raise ValueError("Date must follow YYYY-MM-DD format.")

            return value

        except ValueError as exc:
            print(f"Invalid date: {exc}")


def get_choice_input(
    prompt: str,
    choices: tuple[str, ...]
) -> str:

    if not choices:
        raise ValueError("Choices cannot be empty.")

    print("\nAvailable options:")

    for index, choice in enumerate(choices, start=1):
        print(f"{index}. {choice}")

    while True:
        value = input(prompt).strip()

        if value.isdigit():
            index = int(value)

            if 1 <= index <= len(choices):
                return choices[index - 1]

        for choice in choices:
            if value.casefold() == choice.casefold():
                return choice

        print("Invalid selection. Please select an available option.")


def get_yes_no_input(prompt: str) -> bool:
    while True:
        value = input(prompt).strip().lower()

        if value in ("yes", "y"):
            return True

        if value in ("no", "n"):
            return False

        print("Please enter yes or no.")


def get_transaction_category(transaction_type: str) -> str:

    if transaction_type == "income":
        categories = INCOME_CATEGORIES

    elif transaction_type == "expense":
        categories = EXPENSE_CATEGORIES

    else:
        raise ValueError("Invalid transaction type.")

    return get_choice_input(
        "Select transaction category: ",
        categories
    )
