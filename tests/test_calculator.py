"""Tests for the Calculator class."""

import pytest
from src.sample_python_lib.calculator import Calculator


class TestCalculator:
    """Test cases for Calculator class."""

    def setup_method(self) -> None:
        """Set up test fixtures before each test method."""
        self.calc = Calculator()

    def test_add_integers(self) -> None:
        """Test addition with integers."""
        assert self.calc.add(2, 3) == 5
        assert self.calc.add(-1, 1) == 0
        assert self.calc.add(0, 0) == 0

    def test_add_floats(self) -> None:
        """Test addition with floats."""
        assert self.calc.add(2.5, 3.7) == 6.2
        assert self.calc.add(-1.5, 1.5) == 0.0

    def test_subtract_integers(self) -> None:
        """Test subtraction with integers."""
        assert self.calc.subtract(5, 3) == 2
        assert self.calc.subtract(1, 1) == 0
        assert self.calc.subtract(0, 5) == -5

    def test_subtract_floats(self) -> None:
        """Test subtraction with floats."""
        assert self.calc.subtract(5.5, 3.2) == 2.3
        assert self.calc.subtract(1.0, 1.0) == 0.0

    def test_multiply_integers(self) -> None:
        """Test multiplication with integers."""
        assert self.calc.multiply(3, 4) == 12
        assert self.calc.multiply(-2, 3) == -6
        assert self.calc.multiply(0, 5) == 0

    def test_multiply_floats(self) -> None:
        """Test multiplication with floats."""
        assert self.calc.multiply(2.5, 4.0) == 10.0
        assert self.calc.multiply(-1.5, 2.0) == -3.0

    def test_divide_integers(self) -> None:
        """Test division with integers."""
        assert self.calc.divide(10, 2) == 5
        assert self.calc.divide(7, 3) == 7 / 3
        assert self.calc.divide(-6, 2) == -3

    def test_divide_floats(self) -> None:
        """Test division with floats."""
        assert self.calc.divide(10.0, 2.5) == 4.0
        assert self.calc.divide(7.5, 2.5) == 3.0

    def test_divide_by_zero(self) -> None:
        """Test division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            self.calc.divide(5, 0)

    def test_power_integers(self) -> None:
        """Test power operation with integers."""
        assert self.calc.power(2, 3) == 8
        assert self.calc.power(5, 2) == 25
        assert self.calc.power(3, 0) == 1

    def test_power_floats(self) -> None:
        """Test power operation with floats."""
        assert self.calc.power(2.0, 2.0) == 4.0
        assert self.calc.power(4.0, 0.5) == 2.0

    def test_history_tracking(self) -> None:
        """Test that operations are tracked in history."""
        self.calc.add(1, 2)
        self.calc.multiply(3, 4)
        self.calc.divide(8, 2)

        history = self.calc.get_history()
        assert len(history) == 3
        assert "1 + 2 = 3" in history
        assert "3 * 4 = 12" in history
        assert "8 / 2 = 4.0" in history

    def test_clear_history(self) -> None:
        """Test clearing calculation history."""
        self.calc.add(1, 2)
        self.calc.multiply(3, 4)
        assert len(self.calc.get_history()) == 2

        self.calc.clear_history()
        assert len(self.calc.get_history()) == 0

    def test_history_isolation(self) -> None:
        """Test that history is isolated between calculator instances."""
        calc1 = Calculator()
        calc2 = Calculator()

        calc1.add(1, 2)
        calc2.multiply(3, 4)

        assert len(calc1.get_history()) == 1
        assert len(calc2.get_history()) == 1
        assert "1 + 2 = 3" in calc1.get_history()
        assert "3 * 4 = 12" in calc2.get_history()
