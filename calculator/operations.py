"""Arithmetic operations for the calculator."""


from math import isfinite
from decimal import Decimal, InvalidOperation, Overflow


def _validate_result(num):
    """Check that a result is a valid real number and return it.

    Args:
        num: The result of an arithmetic operation.

    Returns:
        The same number, if it is valid.

    Raises:
        ValueError: If the result is a complex number.
        OverflowError: If the result is infinite or not a number.
    """
    if isinstance(num, complex):
        raise ValueError
    if not isfinite(num):
        raise OverflowError
    return num

def add(a, b):
    """Return the sum of two numbers.

    The calculation uses Decimal, built from the text of each number,
    so decimal values are added exactly (for example, 0.1 + 0.2 is
    0.3). The result is returned as a float.

    Args:
        a: First number.
        b: Second number.

    Returns:
        The sum as a float.
    """
    result = float(Decimal(f"{a}") + Decimal(f"{b}"))
    return _validate_result(result)


def subtract(a, b):
    """Return the difference between two numbers.

    The calculation uses Decimal, built from the text of each number,
    so decimal values are subtracted exactly. The result is returned
    as a float.

    Args:
        a: Number to subtract from.
        b: Number to subtract.

    Returns:
        The difference as a float.
    """
    result = float(Decimal(f"{a}") - Decimal(f"{b}"))
    return _validate_result(result)


def multiply(a, b):
    """Return the product of two numbers.

    The calculation uses Decimal, built from the text of each number,
    so decimal values are multiplied exactly (for example, 0.1 * 3 is
    0.3). The result is returned as a float.

    Args:
        a: First number.
        b: Second number.

    Returns:
        The product as a float.
    """
    result = float(Decimal(f"{a}") * Decimal(f"{b}"))
    return _validate_result(result)


def divide(a, b):
    """Return the quotient of two numbers.

    The calculation uses Decimal, built from the text of each number,
    so decimal values are divided exactly (for example, 0.3 / 0.1 is
    3). The result is returned as a float.

    Args:
        a: The numerator.
        b: The denominator.

    Returns:
        The result of a divided by b.

    Raises:
        ZeroDivisionError: If b is zero (including 0 / 0).
        OverflowError: If the result is infinite.
    """
    try:
        result = float(Decimal(f"{a}") / Decimal(f"{b}"))
    except InvalidOperation:
        raise ZeroDivisionError
    return _validate_result(result)


def power(a, b):
    """Return a number raised to a power.

    The calculation uses Decimal, built from the text of each number.
    The result is returned as a float. 0 raised to 0 is 1.

    Args:
        a: The base.
        b: The exponent.

    Returns:
        The result of a raised to the power of b.

    Raises:
        ZeroDivisionError: If a is zero and b is negative.
        OverflowError: If the result is too large or infinite.
        ValueError: If the result is not a real number.
    """
    if a == b == 0:
        return 1
    if a == 0 and b < 0:
        raise ZeroDivisionError
    try:
        result = float(Decimal(f"{a}") ** Decimal(f"{b}"))
    except InvalidOperation:
        raise ValueError
    except Overflow:
        raise OverflowError
    return _validate_result(result)
