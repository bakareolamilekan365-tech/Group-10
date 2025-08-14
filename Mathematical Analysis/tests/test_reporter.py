# MATHEMATICAL_ANALYSIS_TOOL/tests/test_reporter.py

import unittest
from unittest.mock import patch
import io
import sys
from reporting import Reporter
from expression_parser.ast_nodes import Number, Variable, Addition
from utils.custom_exceptions import PlottingError

class TestReporter(unittest.TestCase):

    def setUp(self):
        self.reporter = Reporter()
        # Capture stdout for testing print statements
        self.held_stdout = sys.stdout
        self.new_stdout = io.StringIO()
        sys.stdout = self.new_stdout

    def tearDown(self):
        # Restore stdout
        sys.stdout = self.held_stdout

    def test_format_expression(self):
        """Test formatting of an AST expression."""
        expr1 = Addition(Variable('x'), Number(5))
        self.assertEqual(self.reporter.format_expression(expr1), "x+5")

        expr2 = Number(123.45)
        self.assertEqual(self.reporter.format_expression(expr2), "123.45")

        expr3 = Variable('y_prime')
        self.assertEqual(self.reporter.format_expression(expr3), "y_prime")

    def test_format_expression_invalid_input(self):
        """Test format_expression with invalid input type."""
        with self.assertRaises(TypeError):
            self.reporter.format_expression("not an expression")

    def test_format_result_float(self):
        """Test formatting a float result."""
        self.assertEqual(self.reporter.format_result(123.45), "Result: 123.45")
        self.assertEqual(self.reporter.format_result(10.0), "Result: 10") # Should be int format

    def test_format_result_integer(self):
        """Test formatting an integer result."""
        self.assertEqual(self.reporter.format_result(100), "Result: 100")
        self.assertEqual(self.reporter.format_result(-5), "Result: -5")

    def test_format_result_other_type(self):
        """Test formatting a non-numeric result."""
        self.assertEqual(self.reporter.format_result("Hello"), "Output: Hello")
        self.assertEqual(self.reporter.format_result([1, 2, 3]), "Output: [1, 2, 3]")

    def test_plot_function_placeholder(self):
        """Test the plot_function placeholder raises PlottingError."""
        with self.assertRaisesRegex(PlottingError, "Plotting functionality is a placeholder"):
            self.reporter.plot_function("x**2", "x", -5, 5, 100)
        
        # Verify that it also prints the placeholder message
        output = self.new_stdout.getvalue()
        self.assertIn("--- Plotting Function ---", output)
        self.assertIn("Plotting functionality is not yet fully implemented", output)
        self.assertIn("Error: Plotting functionality is a placeholder", output) # Error from PlottingError

if __name__ == '__main__':
    unittest.main()
