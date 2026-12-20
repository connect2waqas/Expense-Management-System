from dataclasses import dataclass
from decimal import Decimal

from expense_tracker.utils.money import validate_amount
from expense_tracker.utils.constants import EXPENSE_CATEGORIES


@dataclass
class Budget:
    budget_id : int
    budget_type : str
    amount : Decimal
    month : int
    year : int
    category : str | None = None

    def __post_init__(self):
        if type(self.budget_id) is not int:
            raise TypeError("Budget ID must be an integer.")
        if self.budget_id <= 0:
            raise ValueError("Budget ID must be positive.")
        if not isinstance(self.budget_type,str):
            raise TypeError("It should be string type.")
        if self.budget_type not in ("overall", "category"):
            raise ValueError("Invalid budget type.")
        validate_amount(self.amount)
        if type(self.month) is not int:
            raise TypeError("Month should be integer")
        if self.month < 1 or self.month > 12:
            raise ValueError("Month must be between 1 and 12.")
        if type(self.year) is not int:
            raise TypeError("Year must be an integer.")
        if self.year < 1000 or self.year > 9999:
            raise ValueError("Year must be a four-digit integer.")
        if self.budget_type == "overall":
            if self.category is not None:
                raise ValueError("Category should be None")
        else:
            if self.category is None:
                raise ValueError("category specific budget cannot be none")
            if not isinstance(self.category,str):
                raise TypeError("category should be string type")
            if self.category not in EXPENSE_CATEGORIES:
                raise ValueError("category not exist")