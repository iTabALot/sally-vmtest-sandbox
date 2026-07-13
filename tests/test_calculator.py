import pytest

from calculator import (
    CalculatorError,
    add,
    divide,
    floor_divide,
    modulo,
    multiply,
    negate,
    power,
    subtract,
)


# --- Original tests ---


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 3) == 12


def test_divide():
    assert divide(10, 4) == 2.5


# --- Step 1: Custom exception + zero-division handling ---


def test_divide_by_zero_raises():
    with pytest.raises(CalculatorError):
        divide(1, 0)


def test_divide_by_zero_message():
    with pytest.raises(CalculatorError, match="Cannot divide by zero"):
        divide(1, 0)


# --- Step 2: Input validation ---


def test_rejects_string_input():
    with pytest.raises(CalculatorError):
        add("a", 1)


def test_rejects_none_input():
    with pytest.raises(CalculatorError):
        multiply(None, 1)


def test_rejects_bool_input():
    with pytest.raises(CalculatorError):
        add(True, 1)


def test_rejects_nan_input():
    with pytest.raises(CalculatorError, match="NaN is not a valid input"):
        subtract(float("nan"), 1)


def test_allows_infinity():
    assert add(float("inf"), 1) == float("inf")


# --- Step 4: New operations ---


def test_modulo():
    assert modulo(10, 3) == 1


def test_modulo_by_zero():
    with pytest.raises(CalculatorError):
        modulo(10, 0)


def test_power():
    assert power(2, 10) == 1024


def test_power_overflow():
    with pytest.raises(CalculatorError, match="Result too large"):
        power(10.0, 1000)


def test_floor_divide():
    assert floor_divide(7, 2) == 3


def test_floor_divide_by_zero():
    with pytest.raises(CalculatorError):
        floor_divide(7, 0)


def test_negate():
    assert negate(5) == -5


def test_negate_rejects_string():
    with pytest.raises(CalculatorError):
        negate("x")


# --- Step 5: Edge-case tests ---


def test_add_negative_numbers():
    assert add(-3, -7) == -10


def test_subtract_negative_result():
    assert subtract(3, 10) == -7


def test_multiply_by_zero():
    assert multiply(999, 0) == 0


def test_multiply_negative():
    assert multiply(-3, 4) == -12


def test_divide_integer_result():
    assert divide(10, 2) == 5.0


def test_divide_negative():
    assert divide(-10, 3) == pytest.approx(-3.333333333333)


def test_add_floats():
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_large_numbers():
    result = multiply(10**18, 10**18)
    assert result == 10**36


def test_infinity_arithmetic():
    assert divide(1, float("inf")) == 0.0
