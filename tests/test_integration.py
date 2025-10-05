"""Integration tests for the sample Python library."""

import pytest
from src.sample_python_lib import Calculator, format_number, validate_input, is_prime


class TestIntegration:
    """Integration test cases."""

    def test_calculator_with_utils(self) -> None:
        """Test calculator integration with utility functions."""
        calc = Calculator()

        # Use validate_input to ensure inputs are numbers
        a = validate_input("10")
        b = validate_input("3.5")

        # Perform calculations
        result = calc.add(a, b)

        # Format the result
        formatted = format_number(result, 2)

        assert formatted == "13.50"
        assert "10 + 3.5 = 13.5" in calc.get_history()

    def test_complex_calculation_workflow(self) -> None:
        """Test a complex calculation workflow."""
        calc = Calculator()

        # Step 1: Calculate area of a circle (radius = 5)
        radius = 5
        area = calc.multiply(3.14159, calc.power(radius, 2))

        # Step 2: Calculate perimeter
        perimeter = calc.multiply(2, calc.multiply(3.14159, radius))

        # Step 3: Format results
        area_formatted = format_number(area, 2)
        perimeter_formatted = format_number(perimeter, 2)

        assert area_formatted == "78.54"
        assert perimeter_formatted == "31.42"
        # 4 operations: power, multiply, multiply, multiply
        assert len(calc.get_history()) == 4

    def test_prime_number_calculations(self) -> None:
        """Test calculations involving prime numbers."""
        calc = Calculator()

        # Find sum of first 5 prime numbers
        primes = [2, 3, 5, 7, 11]
        total = 0

        for prime in primes:
            assert is_prime(prime) is True
            total = calc.add(total, prime)

        assert total == 28
        assert "0 + 2 = 2" in calc.get_history()
        assert "2 + 3 = 5" in calc.get_history()
        assert "5 + 5 = 10" in calc.get_history()
        assert "10 + 7 = 17" in calc.get_history()
        assert "17 + 11 = 28" in calc.get_history()

    def test_error_handling_integration(self) -> None:
        """Test error handling across different modules."""
        calc = Calculator()

        # Test division by zero
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.divide(10, 0)

        # Test invalid input validation
        with pytest.raises(ValueError, match="Cannot convert 'invalid' to number"):
            validate_input("invalid")

        # Test prime number validation
        with pytest.raises(
            ValueError, match="Prime numbers must be greater than or equal to 2"
        ):
            is_prime(-5)

    def test_calculator_history_with_mixed_operations(self) -> None:
        """Test calculator history with various operation types."""
        calc = Calculator()

        # Perform various operations
        calc.add(10, 5)
        calc.subtract(20, 8)
        calc.multiply(3, 7)
        calc.divide(15, 3)
        calc.power(2, 4)

        history = calc.get_history()

        assert len(history) == 5
        assert "10 + 5 = 15" in history
        assert "20 - 8 = 12" in history
        assert "3 * 7 = 21" in history
        assert "15 / 3 = 5.0" in history
        assert "2 ^ 4 = 16" in history

    def test_utility_functions_with_calculator_results(self) -> None:
        """Test utility functions with calculator results."""
        calc = Calculator()

        # Calculate some values
        result1 = calc.add(3.14159, 2.71828)
        result2 = calc.multiply(4, 3.14159)

        # Format the results
        formatted1 = format_number(result1, 4)
        formatted2 = format_number(result2, 2)

        # Validate the formatted results
        validated1 = validate_input(formatted1)
        validated2 = validate_input(formatted2)

        assert formatted1 == "5.8599"
        assert formatted2 == "12.57"
        assert validated1 == 5.8599
        assert validated2 == 12.57
