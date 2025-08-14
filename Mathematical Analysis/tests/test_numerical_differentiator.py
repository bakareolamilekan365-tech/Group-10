# MATHEMATICAL_ANALYSIS_TOOL/tests/test_numerical_differentiator.py

import unittest
import math
from calculators.numerical_differentiator import NumericalDifferentiator
from utils.custom_exceptions import InvalidInputError, EvaluationError, ParsingError

class TestNumericalDifferentiator(unittest.TestCase):

    def setUp(self):
        self.differentiator = NumericalDifferentiator()
        self.h_small = 1e-6 # A slightly larger h for robustness in tests

    # --- Forward Difference Tests ---
    def test_forward_difference_linear(self):
        """Test forward difference for a linear function (exact)."""
        # f(x) = 2x + 3, f'(x) = 2
        result = self.differentiator.forward_difference("2*x + 3", "x", 5, self.h_small)
        self.assertAlmostEqual(result, 2.0)

    def test_forward_difference_quadratic(self):
        """Test forward difference for a quadratic function."""
        # f(x) = x^2, f'(x) = 2x. At x=3, f'(3) = 6
        result = self.differentiator.forward_difference("x**2", "x", 3, self.h_small)
        self.assertAlmostEqual(result, 6.0, places=5) # Expect some approximation error

    def test_forward_difference_sine(self):
        """Test forward difference for sine function."""
        # f(x) = sin(x), f'(x) = cos(x). At x=0, f'(0) = cos(0) = 1
        result = self.differentiator.forward_difference("sin(x)", "x", 0, self.h_small)
        self.assertAlmostEqual(result, 1.0, places=5)

    def test_forward_difference_invalid_h(self):
        """Test forward difference with invalid h."""
        with self.assertRaisesRegex(InvalidInputError, "Step size 'h' must be a positive number for forward difference."):
            self.differentiator.forward_difference("x", "x", 0, 0)
        with self.assertRaisesRegex(InvalidInputError, "Step size 'h' must be a positive number for forward difference."):
            self.differentiator.forward_difference("x", "x", 0, -1e-9)

    def test_forward_difference_evaluation_error(self):
        """Test forward difference handling function evaluation errors."""
        # The EvaluationError message comes from analyzer.py
        with self.assertRaisesRegex(EvaluationError, "Error evaluating function for numerical differentiation: Division by zero during evaluation."):
            self.differentiator.forward_difference("1/x", "x", 0, self.h_small) # Division by zero at x=0

    # --- Backward Difference Tests ---
    def test_backward_difference_linear(self):
        """Test backward difference for a linear function (exact)."""
        # f(x) = 2x + 3, f'(x) = 2
        result = self.differentiator.backward_difference("2*x + 3", "x", 5, self.h_small)
        self.assertAlmostEqual(result, 2.0)

    def test_backward_difference_quadratic(self):
        """Test backward difference for a quadratic function."""
        # f(x) = x^2, f'(x) = 2x. At x=3, f'(3) = 6
        result = self.differentiator.backward_difference("x**2", "x", 3, self.h_small)
        self.assertAlmostEqual(result, 6.0, places=5)

    def test_backward_difference_sine(self):
        """Test backward difference for sine function."""
        # f(x) = sin(x), f'(x) = cos(x). At x=0, f'(0) = cos(0) = 1
        result = self.differentiator.backward_difference("sin(x)", "x", 0, self.h_small)
        self.assertAlmostEqual(result, 1.0, places=5)

    def test_backward_difference_invalid_h(self):
        """Test backward difference with invalid h."""
        with self.assertRaisesRegex(InvalidInputError, "Step size 'h' must be a positive number for backward difference."):
            self.differentiator.backward_difference("x", "x", 0, 0)

    def test_backward_difference_evaluation_error(self):
        """Test backward difference handling function evaluation errors."""
        # The EvaluationError message comes from analyzer.py
        with self.assertRaisesRegex(EvaluationError, "Error evaluating function for numerical differentiation: Division by zero during evaluation."):
            self.differentiator.backward_difference("1/x", "x", 0, self.h_small)

    # --- Central Difference Tests ---
    def test_central_difference_linear(self):
        """Test central difference for a linear function (exact)."""
        # f(x) = 2x + 3, f'(x) = 2
        result = self.differentiator.central_difference("2*x + 3", "x", 5, self.h_small)
        self.assertAlmostEqual(result, 2.0)

    def test_central_difference_quadratic(self):
        """Test central difference for a quadratic function (more accurate)."""
        # f(x) = x^2, f'(x) = 2x. At x=3, f'(3) = 6
        result = self.differentiator.central_difference("x**2", "x", 3, self.h_small)
        self.assertAlmostEqual(result, 6.0, places=7) # Central difference is more accurate

    def test_central_difference_sine(self):
        """Test central difference for sine function."""
        # f(x) = sin(x), f'(x) = cos(x). At x=0, f'(0) = cos(0) = 1
        result = self.differentiator.central_difference("sin(x)", "x", 0, self.h_small)
        self.assertAlmostEqual(result, 1.0, places=7)

    def test_central_difference_invalid_h(self):
        """Test central difference with invalid h."""
        with self.assertRaisesRegex(InvalidInputError, "Step size 'h' must be a positive number for central difference."):
            self.differentiator.central_difference("x", "x", 0, 0)

    def test_central_difference_evaluation_error(self):
        """Test central difference handling function evaluation errors."""
        # The EvaluationError message comes from analyzer.py
        with self.assertRaisesRegex(EvaluationError, "Error evaluating function for numerical differentiation: Division by zero during evaluation."):
            self.differentiator.central_difference("1/x", "x", 0, self.h_small)

if __name__ == '__main__':
    unittest.main()
