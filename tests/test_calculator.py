"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()
        a = 100
        b = 2222
        expected = -2122

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()
        a = 100
        b = 2222
        expected = 222200

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 100
        b = 2222
        expected = 0.0450045

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_divide_by_zero_raises_value_error(self):
        """Test that dividing by zero raises ValueError with the exact message."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        # ^ and $ make the match exact, so a changed message (e.g. "XX...XX") fails
        with pytest.raises(ValueError, match="^Cannot divide by zero$"):
            calc.divide(5, 0)


class TestInputRange:
    """Spec (README): inputs outside [-1000000, 1000000] raise InvalidInputException."""

    OUT_OF_RANGE_INPUTS = [
        (1_000_001, 1),    # a is too large
        (-1_000_001, 1),   # a is too small
        (1, 1_000_001),    # b is too large
        (1, -1_000_001),   # b is too small
    ]

    BOUNDARY_INPUTS = [
        (1_000_000, 0, 1_000_000),     # a is exactly the maximum
        (-1_000_000, 0, -1_000_000),   # a is exactly the minimum
        (0, 1_000_000, 1_000_000),     # b is exactly the maximum
        (0, -1_000_000, -1_000_000),   # b is exactly the minimum
    ]

    @pytest.mark.parametrize("a, b", OUT_OF_RANGE_INPUTS)
    def test_add_rejects_out_of_range_input(self, a, b):
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    @pytest.mark.parametrize("a, b", OUT_OF_RANGE_INPUTS)
    def test_subtract_rejects_out_of_range_input(self, a, b):
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.subtract(a, b)

    @pytest.mark.parametrize("a, b", OUT_OF_RANGE_INPUTS)
    def test_multiply_rejects_out_of_range_input(self, a, b):
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.multiply(a, b)

    @pytest.mark.parametrize("a, b", OUT_OF_RANGE_INPUTS)
    def test_divide_rejects_out_of_range_input(self, a, b):
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.divide(a, b)

    @pytest.mark.parametrize("a, b, expected", BOUNDARY_INPUTS)
    def test_boundary_values_are_accepted(self, a, b, expected):
        """The limits themselves (1,000,000 and -1,000,000) are still valid inputs."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_error_message_shows_the_invalid_value(self):
        """The error message tells which value was out of range."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException, match="1000001"):
            calc.add(10, 1_000_001)



