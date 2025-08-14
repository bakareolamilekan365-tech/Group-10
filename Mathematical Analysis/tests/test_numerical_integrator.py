# MATHEMATICAL_ANALYSIS_TOOL/tests/test_numerical_integrator.py

import unittest
import math
from calculators.numerical_integrator import NumericalIntegrator
from utils.custom_exceptions import InvalidInputError, EvaluationError, ParsingError

class TestNumericalIntegrator(unittest.TestCase):

    def setUp(self):
        self.integrator = NumericalIntegrator()

    # --- Trapezoidal Rule Tests ---
    def test_trapezoidal_rule_linear(self):
        """Test trapezoidal rule for a linear function (exact)."""
        # Integral of x from 0 to 1 with any n should be 0.5
        result = self.integrator.trapezoidal_rule("x", "x", 0, 1, 10)
        self.assertAlmostEqual(result, 0.5)

    def test_trapezoidal_rule_quadratic(self):
        """Test trapezoidal rule for a quadratic function."""
        # Integral of x^2 from 0 to 1 should be 1/3
        result = self.integrator.trapezoidal_rule("x**2", "x", 0, 1, 100)
        self.assertAlmostEqual(result, 1/3, places=3) # Higher n for better accuracy

    def test_trapezoidal_rule_sine(self):
        """Test trapezoidal rule for sine function."""
        # Integral of sin(x) from 0 to pi should be 2
        result = self.integrator.trapezoidal_rule("sin(x)", "x", 0, math.pi, 100)
        self.assertAlmostEqual(result, 2.0, places=3)

    def test_trapezoidal_rule_invalid_n(self):
        """Test trapezoidal rule with invalid n."""
        with self.assertRaisesRegex(InvalidInputError, "Number of intervals 'n' must be a positive integer."):
            self.integrator.trapezoidal_rule("x", "x", 0, 1, 0)
        with self.assertRaisesRegex(InvalidInputError, "Number of intervals 'n' must be a positive integer."):
            self.integrator.trapezoidal_rule("x", "x", 0, 1, -5)
        with self.assertRaisesRegex(InvalidInputError, "Number of intervals 'n' must be a positive integer."):
            self.integrator.trapezoidal_rule("x", "x", 0, 1, 10.5)

    def test_trapezoidal_rule_invalid_limits(self):
        """Test trapezoidal rule with invalid integration limits."""
        with self.assertRaisesRegex(InvalidInputError, "Lower limit 'a' must be less than upper limit 'b'."):
            self.integrator.trapezoidal_rule("x", "x", 1, 0, 10)
        with self.assertRaisesRegex(InvalidInputError, "Lower limit 'a' must be less than upper limit 'b'."):
            self.integrator.trapezoidal_rule("x", "x", 1, 1, 10)

    def test_trapezoidal_rule_evaluation_error(self):
        """Test trapezoidal rule handling function evaluation errors."""
        # The EvaluationError message comes from analyzer.py
        with self.assertRaisesRegex(EvaluationError, "Error evaluating function at x=: Division by zero during evaluation."):
            self.integrator.trapezoidal_rule("1/x", "x", -1, 1, 10) # Division by zero at x=0

    # --- Simpson's Rule Tests ---
    def test_simpsons_rule_quadratic(self):
        """Test Simpson's rule for a quadratic function (exact)."""
        # Integral of x^2 from 0 to 1 should be 1/3. Simpson's is exact for quadratics.
        result = self.integrator.simpsons_rule("x**2", "x", 0, 1, 2)
        self.assertAlmostEqual(result, 1/3)

    def test_simpsons_rule_cubic(self):
        """Test Simpson's rule for a cubic function (exact)."""
        # Integral of x^3 from 0 to 1 should be 1/4. Simpson's is exact for cubics.
        result = self.integrator.simpsons_rule("x**3", "x", 0, 1, 2)
        self.assertAlmostEqual(result, 0.25)

    def test_simpsons_rule_sine(self):
        """Test Simpson's rule for sine function."""
        # Integral of sin(x) from 0 to pi should be 2
        result = self.integrator.simpsons_rule("sin(x)", "x", 0, math.pi, 100)
        self.assertAlmostEqual(result, 2.0, places=5) # Simpson's is more accurate

    def test_simpsons_rule_invalid_n(self):
        """Test Simpson's rule with invalid n (not even or not positive)."""
        with self.assertRaisesRegex(InvalidInputError, "Number of subintervals 'n' for Simpson's rule must be a positive, even integer."):
            self.integrator.simpsons_rule("x", "x", 0, 1, 0)
        with self.assertRaisesRegex(InvalidInputError, "Number of subintervals 'n' for Simpson's rule must be a positive, even integer."):
            self.integrator.simpsons_rule("x", "x", 0, 1, 3) # Odd n
        with self.assertRaisesRegex(InvalidInputError, "Number of subintervals 'n' for Simpson's rule must be a positive, even integer."):
            self.integrator.simpsons_rule("x", "x", 0, 1, -2)

    def test_simpsons_rule_invalid_limits(self):
        """Test Simpson's rule with invalid integration limits."""
        with self.assertRaisesRegex(InvalidInputError, "Lower limit 'a' must be less than upper limit 'b'."):
            self.integrator.simpsons_rule("x", "x", 1, 0, 2)
        with self.assertRaisesRegex(InvalidInputError, "Lower limit 'a' must be less than upper limit 'b'."):
            self.integrator.simpsons_rule("x", "x", 1, 1, 2)

    def test_simpsons_rule_evaluation_error(self):
        """Test Simpson's rule handling function evaluation errors."""
        # The EvaluationError message comes from analyzer.py
        with self.assertRaisesRegex(EvaluationError, "Error evaluating function at x=: Division by zero during evaluation."):
            self.integrator.simpsons_rule("1/x", "x", -1, 1, 2) # Division by zero at x=0

if __name__ == '__main__':
    unittest.main()
