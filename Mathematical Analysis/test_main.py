# MATHEMATICAL_ANALYSIS_TOOL/tests/test_main.py

import unittest
from unittest.mock import patch
import io
import sys
import math

# Using absolute imports from the top-level package for tests
from main import run_cli
from utils.custom_exceptions import InvalidInputError, ParsingError, EvaluationError, DifferentiationError, PlottingError

class TestMainCLI(unittest.TestCase):

    def setUp(self):
        """Redirect stdout to capture print statements."""
        self.held_stdout = sys.stdout
        self.new_stdout = io.StringIO()
        sys.stdout = self.new_stdout

    def tearDown(self):
        """Restore stdout."""
        sys.stdout = self.held_stdout

    @patch('builtins.input', side_effect=['exit'])
    def test_exit_command(self, mock_input):
        """Test that the 'exit' command quits the CLI."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Welcome to the Mathematical Analysis Tool!", output)
        self.assertIn("Exiting the tool. Goodbye!", output)

    @patch('builtins.input', side_effect=['help', 'exit'])
    def test_help_command(self, mock_input):
        """Test the 'help' command displays instructions."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Available commands:", output)
        self.assertIn("eval <expression>", output)
        self.assertIn("diff <expression>", output)
        self.assertIn("plot <expression>", output)
        self.assertIn("exit", output)

    @patch('builtins.input', side_effect=['unknown_command', 'exit'])
    def test_unknown_command(self, mock_input):
        """Test handling of an unknown command."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Unknown command. Type 'help' for a list of commands.", output)

    @patch('builtins.input', side_effect=['eval 10 + 5', 'exit'])
    def test_eval_command_no_variables(self, mock_input):
        """Test 'eval' command with a simple numeric expression."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Result: 15", output)

    @patch('builtins.input', side_effect=['eval x*2 x=10', 'exit'])
    def test_eval_command_with_variables(self, mock_input):
        """Test 'eval' command with variables and assignments."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Result: 20", output)

    @patch('builtins.input', side_effect=['eval sin(pi/2) pi=3.1415926535', 'exit'])
    def test_eval_command_with_functions_and_variables(self, mock_input):
        """Test 'eval' with functions and variables."""
        run_cli()
        output = self.new_stdout.getvalue()
        expected_result = math.sin(math.pi/2)
        self.assertIn(f"Result: {expected_result:.7f}".rstrip('0').rstrip('.'), output) 

    @patch('builtins.input', side_effect=['eval x+y x=10', 'exit'])
    def test_eval_command_missing_variable_error(self, mock_input):
        """Test 'eval' command handling missing variable assignment."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Error: Error evaluating expression: Variable 'y' not found in assignment.", output)

    @patch('builtins.input', side_effect=['eval 10/0', 'exit'])
    def test_eval_command_zero_division_error(self, mock_input):
        """Test 'eval' command handling zero division."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Error: Error evaluating expression: Division by zero during evaluation.", output)

    @patch('builtins.input', side_effect=['eval 1 +', 'exit'])
    def test_eval_command_parsing_error(self, mock_input):
        """Test 'eval' command handling parsing errors."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Error: Error evaluating expression (parsing failed): Error parsing expression: Unexpected token", output)

    @patch('builtins.input', side_effect=['diff x**2 x', 'exit'])
    def test_diff_command_valid(self, mock_input):
        """Test 'diff' command with a valid expression."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Derivative: 2*x", output)

    @patch('builtins.input', side_effect=['diff sin(x**2) x', 'exit'])
    def test_diff_command_complex(self, mock_input):
        """Test 'diff' command with a complex chain rule expression."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Derivative: cos(x**2)*2*x", output)

    @patch('builtins.input', side_effect=['diff x**y x', 'exit'])
    def test_diff_command_unsupported(self, mock_input):
        """Test 'diff' command handling unsupported differentiation."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Error: Differentiation not supported for this expression type:", output)

    @patch('builtins.input', side_effect=['diff x**2', 'exit'])
    def test_diff_command_invalid_format(self, mock_input):
        """Test 'diff' command with invalid format."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Error: Invalid 'diff' command format. Expected 'diff <expression> <variable>'.", output)

    @patch('builtins.input', side_effect=['eval x=invalid', 'exit'])
    def test_eval_invalid_assignment_value(self, mock_input):
        """Test eval with invalid assignment value."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Error: Invalid assignment for variable 'x': Value for variable 'x' must be a valid number.", output)

    @patch('builtins.input', side_effect=['eval x+1 1x=5', 'exit'])
    def test_eval_invalid_assignment_name(self, mock_input):
        """Test eval with invalid assignment name."""
        run_cli()
        output = self.new_stdout.getvalue()
        self.assertIn("Error: Invalid assignment for variable '1x': '1x' is not a valid variable name.", output)

    @patch('builtins.input', side_effect=['plot x**2 x 0 5', 'exit'])
    def test_plot_command_placeholder(self, mock_input):
        """Test plot command placeholder functionality."""
        run_cli()
        output = self.new_stdout.getvalue()
        # The PlottingError itself is caught by the CLI's general error handler
        # so we check for the printed message, not the direct exception.
        self.assertIn("--- Plotting Function ---", output)
        self.assertIn("Plotting functionality is not yet fully implemented for direct graphical output in this CLI.", output)
        self.assertIn("You can manually evaluate points to plot them.", output)
        self.assertIn("Error: Plotting functionality is a placeholder and not fully implemented for direct graphical output.", output)

if __name__ == '__main__':
    unittest.main()
