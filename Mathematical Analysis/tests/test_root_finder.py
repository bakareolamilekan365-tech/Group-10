# MATHEMATICAL_ANALYSIS_TOOL/tests/test_root_finder.py

import unittest
import math
# Corrected imports to use absolute paths from the package root for tests
from calculators.root_finder import RootFinder
from utils.custom_exceptions import InvalidInputError, EvaluationError

class TestRootFinder(unittest.TestCase):

    def setUp(self):
        self.finder = RootFinder()

    def test_bisection_method_simple_linear(self):
        """Test bisection method for a linear function f(x) = x - 2, root at x=2."""
        # f(x) = x - 2, root at x=2
        root = self.finder.bisection_method("x - 2", "x", 0, 5, tolerance=1e-6)
        self.assertAlmostEqual(root, 2.0, places=5)

    def test_bisection_method_quadratic(self):
        """Test bisection method for a quadratic function f(x) = x^2 - 4, root at x=2."""
        # f(x) = x^2 - 4, root at x=2 (or -2)
        root = self.finder.bisection_method("x**2 - 4", "x", 0, 5, tolerance=1e-6)
        self.assertAlmostEqual(root, 2.0, places=5)

    def test_bisection_method_sine(self):
        """Test bisection method for sin(x) = 0, root at pi."""
        # f(x) = sin(x), root at x=pi
        root = self.finder.bisection_method("sin(x)", "x", 3, 4, tolerance=1e-6) # Interval around pi
        self.assertAlmostEqual(root, math.pi, places=5)

    def test_bisection_method_opposite_signs_required(self):
        """Test bisection method raises error if f(a) and f(b) don't have opposite signs."""
        with self.assertRaisesRegex(InvalidInputError, "Function must have opposite signs at interval endpoints"):
            self.finder.bisection_method("x**2", "x", 1, 2) # f(1)=1, f(2)=4 (both positive)

    def test_bisection_method_invalid_tolerance(self):
        """Test bisection method with invalid tolerance."""
        with self.assertRaisesRegex(InvalidInputError, "Tolerance must be a positive number."):
            self.finder.bisection_method("x", "x", 0, 1, tolerance=0)
        with self.assertRaisesRegex(InvalidInputError, "Tolerance must be a positive number."):
            self.finder.bisection_method("x", "x", 0, 1, tolerance=-1e-6)

    def test_bisection_method_invalid_max_iterations(self):
        """Test bisection method with invalid max_iterations."""
        with self.assertRaisesRegex(InvalidInputError, "Max iterations must be a positive integer."):
            self.finder.bisection_method("x", "x", 0, 1, max_iterations=0)
        with self.assertRaisesRegex(InvalidInputError, "Max iterations must be a positive integer."):
            self.finder.bisection_method("x", "x", 0, 1, max_iterations=-10)

    def test_bisection_method_evaluation_error(self):
        """Test bisection method handling function evaluation errors."""
        with self.assertRaisesRegex(EvaluationError, "Error evaluating function for bisection method: Division by zero"):
            self.finder.bisection_method("1/x", "x", -1, 1) # Division by zero at x=0 in interval

if __name__ == '__main__':
    unittest.main()
