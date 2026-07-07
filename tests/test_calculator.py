import pytest

from calculator import add, divide, multiply, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 3) == 12


def test_divide():
    assert divide(10, 4) == 2.5


def test_divide_by_zero_raises():
    # Documents current (naive) behaviour; a good test task is to replace
    # this with a friendly error.
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
