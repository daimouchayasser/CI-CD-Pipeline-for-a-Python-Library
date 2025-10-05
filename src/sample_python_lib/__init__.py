"""Sample Python Library for CI/CD demonstration."""

from .calculator import Calculator
from .utils import format_number, validate_input, is_even, is_prime

__version__ = "0.1.0"
__all__ = ["Calculator", "format_number", "validate_input", "is_even", "is_prime"]
