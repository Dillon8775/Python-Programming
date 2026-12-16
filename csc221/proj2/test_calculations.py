import unittest

from proj2.calculations import (
    add,
    subtract,
    multiply,
    divide,
    mean,
    median,
    mode
)

class TestArithmetic(unittest.TestCase):
    """Test suite for arithmetic functions."""

    def test_add(self):
        self.assertEqual(add(5, 3), 8)
        self.assertEqual(add(-5, 3), -2)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(3, 5), -2)

    def test_multiply(self):
        self.assertEqual(multiply(5, 3), 15)
        self.assertEqual(multiply(-5, 3), -15)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(7, 2), 3.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)


class TestStatistics(unittest.TestCase):
    """Test suite for statistical functions."""

    def test_mean(self):
        self.assertEqual(mean([1, 2, 3, 4, 5]), 3)
        self.assertEqual(mean([10, 20, 30]), 20)

    def test_median_odd(self):
        self.assertEqual(median([1, 3, 5]), 3)
        self.assertEqual(median([5, 1, 3]), 3)

    def test_median_even(self):
        self.assertEqual(median([1, 2, 3, 4]), 2.5)
        self.assertEqual(median([10, 20, 30, 40]), 25)

    def test_mode(self):
        self.assertEqual(mode([1, 2, 2, 3, 4]), [2])
        self.assertEqual(mode([1, 1, 2, 2, 3]), [1, 2])

    def test_mode_multiple_values(self):
        self.assertEqual(mode([1, 2, 3]), [1, 2, 3])


if __name__ == "__main__":
    unittest.main()