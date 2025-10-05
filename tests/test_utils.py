"""Tests for utility functions."""

import pytest
from src.sample_python_lib.utils import (
    format_number,
    validate_input,
    is_even,
    is_prime,
)


class TestFormatNumber:
    """Test cases for format_number function."""

    def test_format_integer(self) -> None:
        """Test formatting integers."""
        assert format_number(42) == "42"
        assert format_number(0) == "0"
        assert format_number(-5) == "-5"

    def test_format_float_default_precision(self) -> None:
        """Test formatting floats with default precision."""
        assert format_number(3.14159) == "3.14"
        assert format_number(2.0) == "2.00"
        assert format_number(-1.5) == "-1.50"

    def test_format_float_custom_precision(self) -> None:
        """Test formatting floats with custom precision."""
        assert format_number(3.14159, 4) == "3.1416"
        assert format_number(2.0, 0) == "2"
        assert format_number(1.234567, 3) == "1.235"


class TestValidateInput:
    """Test cases for validate_input function."""

    def test_validate_integer(self) -> None:
        """Test validating integers."""
        assert validate_input(42) == 42
        assert validate_input(0) == 0
        assert validate_input(-5) == -5

    def test_validate_float(self) -> None:
        """Test validating floats."""
        assert validate_input(3.14) == 3.14
        assert validate_input(0.0) == 0.0
        assert validate_input(-2.5) == -2.5

    def test_validate_string_integer(self) -> None:
        """Test validating string integers."""
        assert validate_input("42") == 42
        assert validate_input("0") == 0
        assert validate_input("-5") == -5

    def test_validate_string_float(self) -> None:
        """Test validating string floats."""
        assert validate_input("3.14") == 3.14
        assert validate_input("0.0") == 0.0
        assert validate_input("-2.5") == -2.5

    def test_validate_invalid_string(self) -> None:
        """Test validating invalid strings raises ValueError."""
        with pytest.raises(ValueError, match="Cannot convert 'abc' to number"):
            validate_input("abc")

        with pytest.raises(ValueError, match="Cannot convert '12.34.56' to number"):
            validate_input("12.34.56")

    def test_validate_unsupported_type(self) -> None:
        """Test validating unsupported types raises ValueError."""
        with pytest.raises(ValueError, match="Unsupported type: <class 'list'>"):
            validate_input([1, 2, 3])

        with pytest.raises(ValueError, match="Unsupported type: <class 'dict'>"):
            validate_input({"key": "value"})


class TestIsEven:
    """Test cases for is_even function."""

    def test_even_numbers(self) -> None:
        """Test even numbers return True."""
        assert is_even(2) is True
        assert is_even(0) is True
        assert is_even(100) is True
        assert is_even(-4) is True

    def test_odd_numbers(self) -> None:
        """Test odd numbers return False."""
        assert is_even(1) is False
        assert is_even(3) is False
        assert is_even(99) is False
        assert is_even(-3) is False


class TestIsPrime:
    """Test cases for is_prime function."""

    def test_prime_numbers(self) -> None:
        """Test prime numbers return True."""
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(5) is True
        assert is_prime(7) is True
        assert is_prime(11) is True
        assert is_prime(13) is True
        assert is_prime(17) is True
        assert is_prime(19) is True
        assert is_prime(23) is True
        assert is_prime(29) is True

    def test_non_prime_numbers(self) -> None:
        """Test non-prime numbers return False."""
        # Note: is_prime(1) raises ValueError, so we test it separately
        assert is_prime(4) is False
        assert is_prime(6) is False
        assert is_prime(8) is False
        assert is_prime(9) is False
        assert is_prime(10) is False
        assert is_prime(12) is False
        assert is_prime(15) is False
        assert is_prime(16) is False
        assert is_prime(18) is False
        assert is_prime(20) is False

    def test_edge_cases(self) -> None:
        """Test edge cases for prime numbers."""
        assert is_prime(2) is True  # Smallest prime
        assert is_prime(97) is True  # Large prime
        assert is_prime(100) is False  # Large non-prime

    def test_negative_numbers(self) -> None:
        """Test negative numbers raise ValueError."""
        with pytest.raises(
            ValueError, match="Prime numbers must be greater than or equal to 2"
        ):
            is_prime(-1)

        with pytest.raises(
            ValueError, match="Prime numbers must be greater than or equal to 2"
        ):
            is_prime(0)

        with pytest.raises(
            ValueError, match="Prime numbers must be greater than or equal to 2"
        ):
            is_prime(1)
