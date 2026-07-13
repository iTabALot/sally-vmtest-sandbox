"""A calculator module with input validation, custom exceptions, and extended operations."""

import math


class CalculatorError(Exception):
    pass


class DivisionByZeroError(CalculatorError):
    pass


class InvalidInputError(CalculatorError):
    pass


class OverflowResultError(CalculatorError):
    pass


def _validate_numeric(*args):
    for arg in args:
        if isinstance(arg, bool) or not isinstance(arg, (int, float)):
            raise InvalidInputError(f"Expected a numeric value, got {type(arg).__name__}")
        if math.isnan(arg) or math.isinf(arg):
            raise InvalidInputError(f"Expected a finite number, got {arg}")


def _validate_result(result):
    if isinstance(result, float) and (math.isinf(result) or math.isnan(result)):
        raise OverflowResultError(f"Result is not finite: {result}")
    return result


def add(a, b):
    _validate_numeric(a, b)
    return _validate_result(a + b)


def subtract(a, b):
    _validate_numeric(a, b)
    return _validate_result(a - b)


def multiply(a, b):
    _validate_numeric(a, b)
    return _validate_result(a * b)


def divide(a, b):
    _validate_numeric(a, b)
    if b == 0:
        raise DivisionByZeroError("Cannot divide by zero")
    return _validate_result(a / b)


def power(base, exp):
    _validate_numeric(base, exp)
    try:
        result = base ** exp
    except OverflowError:
        raise OverflowResultError(f"Result of {base} ** {exp} exceeds representable range")
    return _validate_result(result)


def modulo(a, b):
    _validate_numeric(a, b)
    if b == 0:
        raise DivisionByZeroError("Cannot compute modulo with divisor zero")
    return _validate_result(a % b)


def sqrt(a):
    _validate_numeric(a)
    if a < 0:
        raise InvalidInputError("Cannot take square root of a negative number")
    return _validate_result(math.sqrt(a))
