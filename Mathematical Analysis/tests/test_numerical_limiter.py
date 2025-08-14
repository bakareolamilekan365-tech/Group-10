
import unittest
import math
# Corrected imports to use absolute paths from the package root for tests
from calculators.numerical_limiter import NumericalLimiter
from utils.custom_exceptions import InvalidInputError, EvaluationError

class TestNumericalLimiter(unittest.TestCase):

    def setUp(self):
        self.limiter = NumericalLimiter()

    def test_approximate_limit_simple(self):
        """Test limit for a simple continuous function."""
        # lim x->2 (x + 3) = 5
        result = self.limiter.approximate_limit("x + 3", "x", 2)
        self.assertAlmostEqual(result, 5.0, places=5)

    def test_approximate_limit_discontinuity_removable(self):
        """Test limit for a function with a removable discontinuity (x^2-4)/(x-2) at x=2 -> 4."""
        # (x^2 - 4) / (x - 2) = (x-2)(x+2) / (x-2) = x + 2 for x != 2
        result = self.limiter.approximate_limit("(x**2 - 4) / (x - 2)", "x", 2)
        self.assertAlmostEqual(result, 4.0, places=5)

    def test_approximate_limit_left_direction(self):
        """Test limit from the left."""
        # For 1/x as x->0 from left, limit is -infinity. Our numerical method will give a large negative number.
        # This test is more about not raising an error and getting a value.
        result = self.limiter.approximate_limit("1/x", "x", 0, direction='left', delta=1e-6)
        self.assertLess(result, -1e5) # Should be a very large negative number

    def test_approximate_limit_right_direction(self):
        """Test limit from the right."""
        # For 1/x as x->0 from right, limit is +infinity. Our numerical method will give a large positive number.
        result = self.limiter.approximate_limit("1/x", "x", 0, direction='right', delta=1e-6)
        self.assertGreater(result, 1e5) # Should be a very large positive number

    def test_approximate_limit_no_convergence_both_sides(self):
        """Test limit where left and right limits don't converge."""
        # For 1/x as x->0 from both sides, limit does not exist.
        with self.assertRaisesRegex(EvaluationError, "Left and right limits do not converge"):
            self.limiter.approximate_limit("1/x", "x", 0, direction='both', delta=1e-6)

    def test_approximate_limit_invalid_delta(self):
        """Test limit with invalid delta."""
        with self.assertRaisesRegex(InvalidInputError, "Delta must be a positive number."):
            self.limiter.approximate_limit("x", "x", 0, delta=0)
        with self.assertRaisesRegex(InvalidInputError, "Delta must be a positive number."):
            self.limiter.approximate_limit("x", "x", 0, delta=-1e-6)

    def test_approximate_limit_invalid_direction(self):
        """Test limit with invalid direction."""
        with self.assertRaisesRegex(InvalidInputError, "Direction must be 'left', 'right', or 'both'."):
            self.limiter.approximate_limit("x", "x", 0, direction='up')

    def test_approximate_limit_evaluation_error(self):
        """Test limit handling function evaluation errors."""
        with self.assertRaisesRegex(EvaluationError, "Error evaluating function for limit approximation: Variable 'y' not found"):
            self.limiter.approximate_limit("x + y", "x", 1, assignments={"x":1}) # Missing 'y'

if __name__ == '__main__':
    unittest.main()
