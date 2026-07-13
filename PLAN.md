# Implementation Plan: Calculator Improvements

## Overview

Improve `calculator.py` with input validation, error handling, additional operations,
docstrings, and comprehensive test coverage. Each step keeps tests green.

---

## Step 1 -- Custom exception + zero-division handling

**Files:** `calculator.py`, `tests/test_calculator.py`

1. Define `CalculatorError(ValueError)` at the top of `calculator.py`.
2. In `divide`, guard `b == 0` and raise `CalculatorError("Cannot divide by zero")`.
3. Update `test_divide_by_zero_raises` to expect `CalculatorError` instead of `ZeroDivisionError`.
4. Add `test_divide_by_zero_message` asserting the error message string.

**Why first:** Introduces the exception class reused by all later validation. The only
planned test breakage (updating the zero-division test) is handled in the same step.

---

## Step 2 -- Input validation

**Files:** `calculator.py`, `tests/test_calculator.py`

1. Add `_validate_inputs(a, b)` helper:
   - Reject non-`(int, float)` types -> `CalculatorError`.
   - Reject `bool` explicitly (even though `bool` is a subclass of `int`) to prevent
     type-confusion like `add(True, 3) == 4`.
   - Reject `float('nan')` -> `CalculatorError("NaN is not a valid input")`.
   - **Allow** `float('inf')` / `float('-inf')` (well-defined IEEE 754 arithmetic).
2. Call `_validate_inputs(a, b)` at the top of every public function.
3. New tests:
   - `test_rejects_string_input` -- `add("a", 1)` raises `CalculatorError`
   - `test_rejects_none_input` -- `multiply(None, 1)` raises `CalculatorError`
   - `test_rejects_bool_input` -- `add(True, 1)` raises `CalculatorError`
   - `test_rejects_nan_input` -- `subtract(float('nan'), 1)` raises `CalculatorError`
   - `test_allows_infinity` -- `add(float('inf'), 1) == float('inf')`

**Why inline helper over decorator:** At four functions, a plain helper is more explicit
and grep-friendly than a decorator.

---

## Step 3 -- Docstrings

**Files:** `calculator.py`

Add Google-style docstrings to every public function and `CalculatorError`. Each includes:
- One-line summary
- `Args:` with types
- `Returns:` with type
- `Raises:` listing `CalculatorError` conditions

No test changes. Placed after validation so docstrings can accurately describe `Raises` behavior.

---

## Step 4 -- Additional operations

**Files:** `calculator.py`, `tests/test_calculator.py`

| Function       | Behavior   | Extra guard                                                       |
|----------------|------------|-------------------------------------------------------------------|
| `modulo(a, b)` | `a % b`   | Raise `CalculatorError` when `b == 0`                             |
| `power(a, b)`  | `a ** b`   | Catch `OverflowError`, re-raise as `CalculatorError("Result too large")` |
| `floor_divide(a, b)` | `a // b` | Raise `CalculatorError` when `b == 0`                        |
| `negate(a)`    | `-a`       | Single-arg validation via `_validate_input(a)`                    |

Each function calls `_validate_inputs` (or `_validate_input` for `negate`), includes a docstring.

New tests:
- `test_modulo` -- `modulo(10, 3) == 1`
- `test_modulo_by_zero` -- raises `CalculatorError`
- `test_power` -- `power(2, 10) == 1024`
- `test_power_overflow` -- `power(10.0, 1000)` raises `CalculatorError`
- `test_floor_divide` -- `floor_divide(7, 2) == 3`
- `test_floor_divide_by_zero` -- raises `CalculatorError`
- `test_negate` -- `negate(5) == -5`
- `test_negate_rejects_string` -- `negate("x")` raises `CalculatorError`

**Why these four:** Binary arithmetic operators that pair naturally with the existing four.
`sqrt`/`log`/trig belong in `math` and would change the module's scope.

---

## Step 5 -- Edge-case tests

**Files:** `tests/test_calculator.py`

- `test_add_negative_numbers` -- `add(-3, -7) == -10`
- `test_subtract_negative_result` -- `subtract(3, 10) == -7`
- `test_multiply_by_zero` -- `multiply(999, 0) == 0`
- `test_multiply_negative` -- `multiply(-3, 4) == -12`
- `test_divide_integer_result` -- `divide(10, 2) == 5.0`
- `test_divide_negative` -- `divide(-10, 3)` approx `-3.333...`
- `test_add_floats` -- `add(0.1, 0.2)` approx `0.3` (use `pytest.approx`)
- `test_large_numbers` -- `multiply(10**18, 10**18)` does not crash
- `test_infinity_arithmetic` -- `divide(1, float('inf')) == 0.0`

---

## Public API (after all steps)

```
CalculatorError(ValueError)

add(a, b)            -> int | float
subtract(a, b)       -> int | float
multiply(a, b)       -> int | float
divide(a, b)         -> float
modulo(a, b)         -> int | float
power(a, b)          -> int | float
floor_divide(a, b)   -> int | float
negate(a)            -> int | float
```

**Input contract** (enforced by `_validate_inputs`):
- `a`, `b` must be `int` or `float` (not `bool`, `str`, `None`)
- `float('nan')` rejected; `float('inf')` / `float('-inf')` accepted
- For `divide`, `modulo`, `floor_divide`: `b != 0`

---

## Alternatives Considered

| Alternative                      | Verdict  | Reason                                                                 |
|----------------------------------|----------|------------------------------------------------------------------------|
| Return `None` on divide-by-zero  | Rejected | Sentinel values propagate silently; `None + 3` -> confusing `TypeError` |
| Return `float('inf')` on /0      | Rejected | `1/0` is undefined, not infinity; conflates error with valid value     |
| Decorator for validation         | Rejected | Over-engineered at 4 functions; plain helper is clearer                |
| Reject `float('inf')` inputs     | Rejected | Well-defined IEEE 754 arithmetic; rejecting adds friction, no safety   |
| Add `sqrt`/`log`/trig            | Rejected | Changes module scope from arithmetic to scientific; `math` covers these |

---

## Risks

| Risk                                          | Mitigation                                                  |
|-----------------------------------------------|-------------------------------------------------------------|
| Breaking callers catching `ZeroDivisionError`  | Acceptable for sandbox; `CalculatorError` subclasses `ValueError` |
| Rejecting `bool` is opinionated                | Easy to relax later by removing the `isinstance(a, bool)` check |
| `power(10, 10**9)` could exhaust memory        | Documented limitation; capping exponent size is over-engineering |
