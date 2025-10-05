"""Utility functions for the sample Python library."""

from typing import Union


def format_number(number: Union[int, float], precision: int = 2) -> str:
    """Format a number with specified precision.

    Args:
        number: Number to format
        precision: Number of decimal places

    Returns:
        Formatted number as string
    """
    if isinstance(number, int):
        return str(number)
    return f"{number:.{precision}f}"


def validate_input(value: Union[int, float, str]) -> Union[int, float]:
    """Validate and convert input to number.

    Args:
        value: Input value to validate

    Returns:
        Converted number

    Raises:
        ValueError: If value cannot be converted to number
    """
    if isinstance(value, (int, float)):
        return value

    if isinstance(value, str):
        try:
            # Try to convert to int first
            if "." not in value:
                return int(value)
            # Then try float
            return float(value)
        except ValueError as e:
            raise ValueError(f"Cannot convert '{value}' to number") from e

    raise ValueError(f"Unsupported type: {type(value)}")


def is_even(number: int) -> bool:
    """Check if a number is even.

    Args:
        number: Number to check

    Returns:
        True if number is even, False otherwise
    """
    return number % 2 == 0


def is_prime(number: int) -> bool:
    """Check if a number is prime.

    Args:
        number: Number to check

    Returns:
        True if number is prime, False otherwise

    Raises:
        ValueError: If number is less than 2
    """
    if number < 2:
        raise ValueError("Prime numbers must be greater than or equal to 2")

    if number == 2:
        return True

    if number % 2 == 0:
        return False

    for i in range(3, int(number**0.5) + 1, 2):
        if number % i == 0:
            return False

    return True
