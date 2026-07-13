import pytest

from calculator import (
    add, subtract, multiply, divide,
    power, modulo, floor_divide, absolute, negate,
)


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 3) == 12


def test_divide():
    assert divide(10, 4) == 2.5


def test_divide_by_zero_raises():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(1, 0)


@pytest.mark.parametrize("func", [add, subtract, multiply, divide])
@pytest.mark.parametrize("bad_input", ["a", None, [1], {}])
def test_type_error_on_non_numeric(func, bad_input):
    with pytest.raises(TypeError, match="Expected a numeric value"):
        func(bad_input, 1)
    with pytest.raises(TypeError, match="Expected a numeric value"):
        func(1, bad_input)


def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1
    assert power(2, -1) == 0.5


def test_modulo():
    assert modulo(10, 3) == 1
    assert modulo(7, 2) == 1


def test_modulo_by_zero_raises():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        modulo(10, 0)


def test_floor_divide():
    assert floor_divide(10, 3) == 3
    assert floor_divide(7, 2) == 3


def test_floor_divide_by_zero_raises():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        floor_divide(10, 0)


def test_absolute():
    assert absolute(-5) == 5
    assert absolute(5) == 5
    assert absolute(0) == 0


def test_negate():
    assert negate(5) == -5
    assert negate(-3) == 3
    assert negate(0) == 0


@pytest.mark.parametrize("func", [power, modulo, floor_divide])
@pytest.mark.parametrize("bad_input", ["a", None, [1], {}])
def test_new_binary_ops_type_error(func, bad_input):
    with pytest.raises(TypeError, match="Expected a numeric value"):
        func(bad_input, 1)
    with pytest.raises(TypeError, match="Expected a numeric value"):
        func(1, bad_input)


@pytest.mark.parametrize("func", [absolute, negate])
@pytest.mark.parametrize("bad_input", ["a", None, [1], {}])
def test_unary_ops_type_error(func, bad_input):
    with pytest.raises(TypeError, match="Expected a numeric value"):
        func(bad_input)


# --- Edge-case tests ---

def test_add_negative_numbers():
    assert add(-2, -3) == -5
    assert add(-2, 3) == 1


def test_subtract_negative_result():
    assert subtract(3, 5) == -2


def test_multiply_negative_numbers():
    assert multiply(-2, 3) == -6
    assert multiply(-2, -3) == 6


def test_divide_negative_numbers():
    assert divide(-10, 2) == -5.0
    assert divide(-10, -2) == 5.0


def test_operations_with_floats():
    assert add(1.5, 2.5) == 4.0
    assert subtract(5.5, 2.2) == pytest.approx(3.3)
    assert multiply(2.5, 4.0) == 10.0
    assert divide(7.5, 2.5) == 3.0


def test_large_values():
    big = 10 ** 18
    assert add(big, big) == 2 * big
    assert multiply(big, 0) == 0
    assert divide(big, 1) == big


def test_floor_divide_negative():
    assert floor_divide(-7, 2) == -4
    assert floor_divide(7, -2) == -4


def test_modulo_negative():
    assert modulo(-7, 2) == 1
    assert modulo(7, -2) == -1


def test_floor_divide_floats():
    assert floor_divide(7.5, 2.0) == 3.0


def test_modulo_floats():
    assert modulo(7.5, 2.0) == pytest.approx(1.5)


def test_power_zero_base():
    assert power(0, 5) == 0
    assert power(0, 0) == 1


def test_power_zero_base_negative_exponent_raises():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        power(0, -1)
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        power(0, -5)


def test_absolute_float():
    assert absolute(-3.14) == pytest.approx(3.14)


def test_negate_float():
    assert negate(2.5) == -2.5
    assert negate(-2.5) == 2.5


def test_add_zero_identity():
    assert add(42, 0) == 42
    assert add(0, 42) == 42


def test_multiply_zero():
    assert multiply(42, 0) == 0
    assert multiply(0, 42) == 0


def test_multiply_one_identity():
    assert multiply(42, 1) == 42
    assert multiply(1, 42) == 42


def test_divide_one_identity():
    assert divide(42, 1) == 42.0


def test_negate_double():
    assert negate(negate(7)) == 7
