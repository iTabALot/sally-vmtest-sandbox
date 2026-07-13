"""A deliberately small and naive calculator module.

Test tasks for the VM worker fabric point at this file: it has obvious,
bounded improvements an agent can make (input validation, more operations,
docstrings, edge cases) without any external dependencies.
"""


def _validate_numeric(*args):
    """Raise TypeError if any argument is not int or float."""
    for arg in args:
        if not isinstance(arg, (int, float)):
            raise TypeError(f"Expected a numeric value, got {type(arg).__name__}")


def add(a, b):
    """Return the sum of a and b."""
    _validate_numeric(a, b)
    return a + b


def subtract(a, b):
    """Return a minus b."""
    _validate_numeric(a, b)
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    _validate_numeric(a, b)
    return a * b


def divide(a, b):
    """Return a divided by b."""
    _validate_numeric(a, b)
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a, b):
    """Return a raised to the power of b."""
    _validate_numeric(a, b)
    if a == 0 and b < 0:
        raise ValueError("Cannot divide by zero")
    return a ** b


def modulo(a, b):
    """Return the remainder of a divided by b."""
    _validate_numeric(a, b)
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a % b


def floor_divide(a, b):
    """Return the floor of a divided by b."""
    _validate_numeric(a, b)
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a // b


def absolute(a):
    """Return the absolute value of a."""
    _validate_numeric(a)
    return abs(a)


def negate(a):
    """Return the negation of a."""
    _validate_numeric(a)
    return -a
