import math


OPERATIONS = {
    "add": lambda a, b: a + b,
    "subtract": lambda a, b: a - b,
    "multiply": lambda a, b: a * b,
    "divide": lambda a, b: a / b,
}


def calculate(a_value, b_value, operation):
    """Return a finite arithmetic result, or an explanatory validation error."""
    if isinstance(a_value, bool) or isinstance(b_value, bool):
        return None, "Values a and b must be numbers."
    try:
        a = float(a_value)
        b = float(b_value)
    except (TypeError, ValueError, OverflowError):
        return None, "Values a and b must be numbers."

    if not math.isfinite(a) or not math.isfinite(b):
        return None, "Values a and b must be finite numbers."
    if not isinstance(operation, str) or operation not in OPERATIONS:
        return None, "Choose add, subtract, multiply or divide."
    if operation == "divide" and b == 0:
        return None, "Cannot divide by zero."

    try:
        result = OPERATIONS[operation](a, b)
    except OverflowError:
        return None, "The result is too large to calculate."
    if not math.isfinite(result):
        return None, "The result is too large to calculate."
    if result.is_integer() and abs(result) <= 2**53:
        result = int(result)
    return result, None
