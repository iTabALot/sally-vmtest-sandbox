"""A calculator module with input validation, error handling, and arithmetic operations."""

import math


class CalculatorError(ValueError):
    """Raised when a calculator operation receives invalid input or cannot complete."""


def _validate_input(a):
    if isinstance(a, bool):
        raise CalculatorError(f"Expected a number, got {type(a).__name__}")
    if not isinstance(a, (int, float)):
        raise CalculatorError(f"Expected a number, got {type(a).__name__}")
    if isinstance(a, float) and math.isnan(a):
        raise CalculatorError("NaN is not a valid input")


def _validate_inputs(a, b):
    _validate_input(a)
    _validate_input(b)


def add(a, b):
    """Add two numbers.

    Args:
        a (int | float): First operand.
        b (int | float): Second operand.

    Returns:
        int | float: The sum of a and b.

    Raises:
        CalculatorError: If either argument is not a valid number.
    """
    _validate_inputs(a, b)
    return a + b


def subtract(a, b):
    """Subtract b from a.

    Args:
        a (int | float): First operand.
        b (int | float): Second operand.

    Returns:
        int | float: The difference a - b.

    Raises:
        CalculatorError: If either argument is not a valid number.
    """
    _validate_inputs(a, b)
    return a - b


def multiply(a, b):
    """Multiply two numbers.

    Args:
        a (int | float): First operand.
        b (int | float): Second operand.

    Returns:
        int | float: The product of a and b.

    Raises:
        CalculatorError: If either argument is not a valid number.
    """
    _validate_inputs(a, b)
    return a * b


def divide(a, b):
    """Divide a by b.

    Args:
        a (int | float): Numerator.
        b (int | float): Denominator.

    Returns:
        float: The quotient a / b.

    Raises:
        CalculatorError: If either argument is not a valid number, or if b is zero.
    """
    _validate_inputs(a, b)
    if b == 0:
        raise CalculatorError("Cannot divide by zero")
    return a / b


def modulo(a, b):
    """Compute the remainder of a divided by b.

    Args:
        a (int | float): Dividend.
        b (int | float): Divisor.

    Returns:
        int | float: The remainder a % b.

    Raises:
        CalculatorError: If either argument is not a valid number, or if b is zero.
    """
    _validate_inputs(a, b)
    if b == 0:
        raise CalculatorError("Cannot divide by zero")
    return a % b


def power(a, b):
    """Raise a to the power of b.

    Args:
        a (int | float): Base.
        b (int | float): Exponent.

    Returns:
        int | float: The result of a ** b.

    Raises:
        CalculatorError: If either argument is not a valid number, or if the result overflows.
    """
    _validate_inputs(a, b)
    try:
        return a ** b
    except OverflowError:
        raise CalculatorError("Result too large")


def floor_divide(a, b):
    """Divide a by b and floor the result.

    Args:
        a (int | float): Numerator.
        b (int | float): Denominator.

    Returns:
        int | float: The floored quotient a // b.

    Raises:
        CalculatorError: If either argument is not a valid number, or if b is zero.
    """
    _validate_inputs(a, b)
    if b == 0:
        raise CalculatorError("Cannot divide by zero")
    return a // b


def negate(a):
    """Negate a number.

    Args:
        a (int | float): The number to negate.

    Returns:
        int | float: The negation -a.

    Raises:
        CalculatorError: If the argument is not a valid number.
    """
    _validate_input(a)
    return -a
