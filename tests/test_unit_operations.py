"""Unit tests for calculator operations."""

import pytest
from calculator.operations import add, divide, multiply, subtract


class TestAddition:
    """Test cases for the add function."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        assert add(5, 3) == 8

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        assert add(-5, -3) == -8

    def test_add_positive_and_negative(self):
        """Test adding a positive and negative number."""
        assert add(5, -3) == 2
        assert add(-5, 3) == -2

    def test_add_with_zero(self):
        """Test adding with zero."""
        assert add(0, 5) == 5
        assert add(5, 0) == 5
        assert add(0, 0) == 0

    def test_add_floats(self):
        """Test adding float numbers."""
        assert add(2.5, 3.7) == pytest.approx(6.2)
        assert add(-2.5, 1.5) == pytest.approx(-1.0)

    def test_add_large_numbers(self):
        """Test adding large numbers."""
        assert add(1000000, 2000000) == 3000000


class TestSubtraction:
    """Test cases for the subtract function."""

    def test_subtract_positive_numbers(self):
        """Test subtracting two positive numbers."""
        assert subtract(5, 3) == 2

    def test_subtract_negative_numbers(self):
        """Test subtracting two negative numbers."""
        assert subtract(-5, -3) == -2

    def test_subtract_positive_and_negative(self):
        """Test subtracting positive and negative numbers."""
        assert subtract(5, -3) == 8
        assert subtract(-5, 3) == -8

    def test_subtract_with_zero(self):
        """Test subtracting with zero."""
        assert subtract(5, 0) == 5
        assert subtract(0, 5) == -5
        assert subtract(0, 0) == 0

    def test_subtract_floats(self):
        """Test subtracting float numbers."""
        assert subtract(5.5, 2.3) == pytest.approx(3.2)
        assert subtract(-5.5, 2.3) == pytest.approx(-7.8)

    def test_subtract_large_numbers(self):
        """Test subtracting large numbers."""
        assert subtract(5000000, 2000000) == 3000000


class TestMultiplication:
    """Test cases for the multiply function."""

    def test_multiply_positive_numbers(self):
        """Test multiplying two positive numbers."""
        assert multiply(5, 3) == 15

    def test_multiply_negative_numbers(self):
        """Test multiplying two negative numbers."""
        assert multiply(-5, -3) == 15

    def test_multiply_positive_and_negative(self):
        """Test multiplying positive and negative numbers."""
        assert multiply(5, -3) == -15
        assert multiply(-5, 3) == -15

    def test_multiply_with_zero(self):
        """Test multiplying with zero."""
        assert multiply(0, 5) == 0
        assert multiply(5, 0) == 0
        assert multiply(0, 0) == 0

    def test_multiply_with_one(self):
        """Test multiplying with one."""
        assert multiply(1, 5) == 5
        assert multiply(5, 1) == 5

    def test_multiply_floats(self):
        """Test multiplying float numbers."""
        assert multiply(2.5, 4.0) == pytest.approx(10.0)
        assert multiply(-2.5, 3.0) == pytest.approx(-7.5)

    def test_multiply_large_numbers(self):
        """Test multiplying large numbers."""
        assert multiply(1000, 2000) == 2000000


class TestDivision:
    """Test cases for the divide function."""

    def test_divide_positive_numbers(self):
        """Test dividing two positive numbers."""
        assert divide(10, 2) == 5.0

    def test_divide_negative_numbers(self):
        """Test dividing two negative numbers."""
        assert divide(-10, -2) == 5.0

    def test_divide_positive_and_negative(self):
        """Test dividing positive and negative numbers."""
        assert divide(10, -2) == -5.0
        assert divide(-10, 2) == -5.0

    def test_divide_by_one(self):
        """Test dividing by one."""
        assert divide(5, 1) == 5.0

    def test_divide_zero_by_number(self):
        """Test dividing zero by a number."""
        assert divide(0, 5) == 0.0

    def test_divide_by_zero(self):
        """Test dividing by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(5, 0)

    def test_divide_floats(self):
        """Test dividing float numbers."""
        assert divide(7.5, 2.5) == pytest.approx(3.0)
        assert divide(-7.5, 2.5) == pytest.approx(-3.0)

    def test_divide_with_remainder(self):
        """Test division with remainder."""
        assert divide(7, 3) == pytest.approx(2.333333, rel=1e-5)

    def test_divide_large_numbers(self):
        """Test dividing large numbers."""
        assert divide(1000000, 1000) == 1000.0
