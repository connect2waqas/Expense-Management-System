from decimal import Decimal, InvalidOperation


def validate_amount(amount: Decimal) -> Decimal:
    if not isinstance(amount, Decimal):
        raise TypeError("Enter amount must be decimal")
    elif not amount.is_finite():
        raise ValueError("Amount must be finite number.")
    elif amount <= 0:
        raise ValueError("Amount must be greater than Zero")
    elif amount.as_tuple().exponent < -2:
        raise ValueError("Amount cannot have more than two decimal places.")
    else:
        return amount


def parse_amount(value: str) -> Decimal:
    if not isinstance(value, str):
        raise TypeError("Amount must be provided as a string")
    new_string = value.strip()
    if not new_string:
        raise ValueError("Amount cannot be empty.")
    if "e" in new_string.lower():
        raise ValueError("Scientific notation is not allowed.")
    try:
        result = Decimal(new_string)
    except InvalidOperation as exc:
        raise ValueError("Amount must be a valid number") from exc
    new_value = validate_amount(result)
    return new_value

    
