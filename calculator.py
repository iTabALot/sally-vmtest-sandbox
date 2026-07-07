"""A deliberately small and naive calculator module.

Test tasks for the VM worker fabric point at this file: it has obvious,
bounded improvements an agent can make (input validation, more operations,
docstrings, edge cases) without any external dependencies.
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    # Naive: no zero-division handling yet.
    return a / b
