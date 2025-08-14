# MATHEMATICAL_ANALYSIS_TOOL/tests/test_ode_solver.py

import unittest
import math
# Corrected imports to use absolute paths from the package root for tests
from calculators.ode_solver import ODESolver
from utils.custom_exceptions import InvalidInputError, EvaluationError

class TestODESolver(unittest.TestCase):

    def setUp(self):
        self.solver = ODESolver()

    def test_euler_method_simple_growth(self):
        """Test Euler's method for dy/dt = y (solution y = y0 * e^t)."""
        # y' = y, y(0) = 1. Solution: y = e^t. At t=1, y=e.
        # Using Euler's method, it's an approximation.
        t0, tf, y0 = 0.0, 1.0, 1.0
        num_steps = 100
        solution_points = self.solver.euler_method("y", "t", "y", y0, t0, tf, num_steps)
        
        last_t, last_y = solution_points[-1]
        self.assertAlmostEqual(last_t, tf)
        # Euler's method underestimates e^t. So, it should be less than math.e but close.
        self.assertLess(last_y, math.e)
        self.assertAlmostEqual(last_y, math.e, places=2) # Check for reasonable approximation

    def test_euler_method_linear_decay(self):
        """Test Euler's method for dy/dt = -y (solution y = y0 * e^-t)."""
        # y' = -y, y(0) = 1. Solution: y = e^-t. At t=1, y=e^-1.
        t0, tf, y0 = 0.0, 1.0, 1.0
        num_steps = 100
        solution_points = self.solver.euler_method("-y", "t", "y", y0, t0, tf, num_steps)
        
        last_t, last_y = solution_points[-1]
        self.assertAlmostEqual(last_t, tf)
        self.assertAlmostEqual(last_y, math.exp(-1), places=2)

    def test_euler_method_with_t(self):
        """Test Euler's method for dy/dt = t."""
        # y' = t, y(0) = 0. Solution: y = t^2 / 2. At t=2, y=2.
        t0, tf, y0 = 0.0, 2.0, 0.0
        num_steps = 200
        solution_points = self.solver.euler_method("t", "t", "y", y0, t0, tf, num_steps)
        
        last_t, last_y = solution_points[-1]
        self.assertAlmostEqual(last_t, tf)
        self.assertAlmostEqual(last_y, 2.0, places=2)

    def test_euler_method_invalid_num_steps(self):
        """Test Euler's method with invalid number of steps."""
        with self.assertRaisesRegex(InvalidInputError, "Number of steps must be a positive integer."):
            self.solver.euler_method("y", "t", "y", 0, 0, 1, 0)
        with self.assertRaisesRegex(InvalidInputError, "Number of steps must be a positive integer."):
            self.solver.euler_method("y", "t", "y", 0, 0, 1, -10)

    def test_euler_method_invalid_time_limits(self):
        """Test Euler's method with invalid time limits."""
        with self.assertRaisesRegex(InvalidInputError, "Initial time t0 must be less than final time tf."):
            self.solver.euler_method("y", "t", "y", 0, 1, 0, 10)
        with self.assertRaisesRegex(InvalidInputError, "Initial time t0 must be less than final time tf."):
            self.solver.euler_method("y", "t", "y", 0, 1, 1, 10)

    def test_euler_method_evaluation_error(self):
        """Test Euler's method handling function evaluation errors."""
        with self.assertRaisesRegex(EvaluationError, "Error during ODE solution at t="):
            self.solver.euler_method("1/(y-1)", "t", "y", 1, 0, 1, 10) # Division by zero if y starts at 1

if __name__ == '__main__':
    unittest.main()
