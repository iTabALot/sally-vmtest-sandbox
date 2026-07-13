import math

import pytest

from calculator import (
    DivisionByZeroError,
    InvalidInputError,
    OverflowResultError,
    add,
    divide,
    modulo,
    multiply,
    power,
    sqrt,
    subtract,
)


# --- Basic arithmetic ---


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 3) == 12


def test_divide():
    assert divide(10, 4) == 2.5


def test_divide_by_zero_raises():
    with pytest.raises(DivisionByZeroError):
        divide(1, 0)


# --- New operations ---


def test_power():
    assert power(2, 10) == 1024


def test_power_fractional_exponent():
    assert power(9, 0.5) == pytest.approx(3.0)


def test_modulo():
    assert modulo(10, 3) == 1


def test_modulo_by_zero_raises():
    with pytest.raises(DivisionByZeroError):
        modulo(10, 0)


def test_sqrt():
    assert sqrt(25) == 5.0


def test_sqrt_zero():
    assert sqrt(0) == 0.0


def test_sqrt_negative_raises():
    with pytest.raises(InvalidInputError):
        sqrt(-1)


# --- Input validation ---


@pytest.mark.parametrize("bad_input", ["two", None, [1], {"a": 1}, True, False])
def test_add_rejects_non_numeric(bad_input):
    with pytest.raises(InvalidInputError):
        add(bad_input, 1)


@pytest.mark.parametrize("bad_input", ["x", None, True])
def test_subtract_rejects_non_numeric(bad_input):
    with pytest.raises(InvalidInputError):
        subtract(1, bad_input)


@pytest.mark.parametrize("bad_input", ["x", None, True])
def test_multiply_rejects_non_numeric(bad_input):
    with pytest.raises(InvalidInputError):
        multiply(bad_input, 1)


@pytest.mark.parametrize("bad_input", ["x", None, True])
def test_divide_rejects_non_numeric(bad_input):
    with pytest.raises(InvalidInputError):
        divide(bad_input, 1)


@pytest.mark.parametrize("bad_input", ["x", None, True])
def test_power_rejects_non_numeric(bad_input):
    with pytest.raises(InvalidInputError):
        power(bad_input, 2)


@pytest.mark.parametrize("bad_input", ["x", None, True])
def test_modulo_rejects_non_numeric(bad_input):
    with pytest.raises(InvalidInputError):
        modulo(bad_input, 2)


@pytest.mark.parametrize("bad_input", ["x", None, True])
def test_sqrt_rejects_non_numeric(bad_input):
    with pytest.raises(InvalidInputError):
        sqrt(bad_input)


# --- NaN / infinity rejection ---


def test_rejects_nan_input():
    with pytest.raises(InvalidInputError):
        add(float("nan"), 1)


def test_rejects_inf_input():
    with pytest.raises(InvalidInputError):
        multiply(float("inf"), 1)


def test_rejects_neg_inf_input():
    with pytest.raises(InvalidInputError):
        subtract(float("-inf"), 1)


# --- Overflow result rejection ---


def test_power_overflow_raises():
    with pytest.raises(OverflowResultError):
        power(10.0, 1000)
