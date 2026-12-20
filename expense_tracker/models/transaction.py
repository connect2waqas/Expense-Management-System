from dataclasses import dataclass
from decimal import Decimal
from datetime import date

from expense_tracker.utils.money import validate_amount

INCOME_CATEGORIES = (
    "Salary",
    "Freelancing",
    "Business",
    "Investment",
    "Gift",
    "Other"
)

EXPENSE_CATEGORIES = (
    "Food",
    "Transport",
    "Education",
    "Shopping",
    "Healthcare",
    "Entertainment",
    "Bills",
    "Other"
)


@dataclass
class Transaction:
    transaction_id: int
    transaction_type: str
    amount: Decimal
    category: str
    date: str
    description: str = ""

    def __post_init__(self):
        if type(self.transaction_id) is not int:
            raise TypeError("Transaction ID must be an integer.")
        if self.transaction_id <= 0:
            raise ValueError("Transaction ID must be positive.")
        if not isinstance(self.transaction_type,str):
            raise TypeError("Transaction should be string type")
        if self.transaction_type not in ("expense","income"):
            raise ValueError("Transaction must be expense or income")
        
        validate_amount(self.amount)

        if not isinstance(self.category,str):
            raise TypeError("Category must be of string type")
        
        if self.transaction_type == "income":
            allowed_categories = INCOME_CATEGORIES
        else:
            allowed_categories = EXPENSE_CATEGORIES

        if self.category not in allowed_categories:
            raise ValueError("Invalid category.")
        
        if not isinstance(self.date, str):
            raise TypeError("Date must be of string type")
        try:
            parsed_date = date.fromisoformat(self.date)
        except ValueError as exc:
            raise ValueError("Transaction date must be a valid calendar date.") from exc
        if parsed_date.isoformat() != self.date:
            raise ValueError("Transaction date must follow YYYY-MM-DD format.")
        if not isinstance(self.description, str):
            raise TypeError("Transaction description must be a string.")