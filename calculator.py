from typing import Union
Number = Union[int, float]

def divide(a: Number, b: Number) -> float:
    """Return a / b. Raise ZeroDivisionError if b == 0."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("a and b must be numbers")
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def divide_safe(a: Number, b: Number):
    try:
        return divide(a, b)
    except ZeroDivisionError:
        return "Error: cannot divide by zero"
