# mathematical_analysis_tool/tests/test_analyzer.py

import unittest
import math
from symbolic_analyzer.analyzer import SymbolicAnalyzer
from expression_parser.ast_nodes import Number, Variable, Addition, Multiplication, Cosine
from utils.custom_exceptions import InvalidInputError, ParsingError, EvaluationError, DifferentiationError

class TestSymbolicAnalyzer(unittest.TestCase):

    def setUp(self):
        """Set up a new SymbolicAnalyzer instance for each test."""
        self.analyzer = SymbolicAnalyzer()

    # --- Test parse_expression ---
    def test_parse_expression_valid(self):
        """Test parsing a valid expression."""
        ast = self.analyzer.parse_expression("x + 2*y - sin(z)")
        self.assertIsNotNone(ast)
        self.assertEqual(str(ast), "x+2*y-sin(z)")

    def test_parse_expression_empty_string(self):
        """Test parsing an empty expression string."""
        with self.assertRaisesRegex(InvalidInputError, "Expression string cannot be empty."):
            self.analyzer.parse_expression("")

    def test_parse_expression_invalid_syntax(self):
        """Test parsing an expression with invalid syntax."""
        with self.assertRaisesRegex(ParsingError, "Error parsing expression: Unexpected token"):
            self.analyzer.parse_expression("1 + + 2")
        with self.assertRaisesRegex(ParsingError, "Error parsing expression: Expected token type 'RPAREN'"):
            self.analyzer.parse_expression("sin(x")

    # --- Test evaluate_expression ---
    def test_evaluate_expression_no_variables(self):
        """Test evaluation of an expression with no variables."""
        self.assertAlmostEqual(self.analyzer.evaluate_expression("10 + 5 * 2"), 20.0)
        self.assertAlmostEqual(self.analyzer.evaluate_expression("sin(0) + cos(0)"), 1.0)

    def test_evaluate_expression_with_variables(self):
        """Test evaluation of an expression with variables and assignments."""
        self.assertAlmostEqual(self.analyzer.evaluate_expression("x + y", {"x": 5, "y": 3}), 8.0)
        self.assertAlmostEqual(self.analyzer.evaluate_expression("2 * x**2", {"x": 3}), 18.0)
        self.assertAlmostEqual(self.analyzer.evaluate_expression("sin(val) + cos(val)", {"val": math.pi/2}), 1.0) # sin(pi/2)=1, cos(pi/2)=0

    def test_evaluate_expression_missing_variable(self):
        """Test evaluation with a missing variable assignment."""
        with self.assertRaisesRegex(EvaluationError, "Error evaluating expression: Variable 'y' not found in assignment."):
            self.analyzer.evaluate_expression("x + y", {"x": 5})

    def test_evaluate_expression_zero_division(self):
        """Test evaluation with division by zero."""
        with self.assertRaisesRegex(EvaluationError, "Division by zero during evaluation."):
            self.analyzer.evaluate_expression("10 / (x - 5)", {"x": 5})

    def test_evaluate_expression_invalid_assignment_value(self):
        """Test evaluation with an invalid value in assignments."""
        with self.assertRaisesRegex(InvalidInputError, "Invalid assignment for variable 'x': Value for variable 'x' must be a valid number."):
            self.analyzer.evaluate_expression("x + 1", {"x": "abc"})

    def test_evaluate_expression_invalid_assignment_name(self):
        """Test evaluation with an invalid variable name in assignments."""
        with self.assertRaisesRegex(InvalidInputError, "Invalid assignment for variable '1x': '1x' is not a valid variable name."):
            self.analyzer.evaluate_expression("x + 1", {"1x": 5})

    # --- Test differentiate_expression ---
    def test_differentiate_expression_valid(self):
        """Test differentiation of a valid expression."""
        # d/dx(x**2 + 3*x + 5) = 2*x + 3
        derivative_ast = self.analyzer.differentiate_expression("x**2 + 3*x + 5", "x")
        self.assertEqual(str(derivative_ast), "2*x+3")
        self.assertAlmostEqual(derivative_ast.evaluate({"x": 2}), 7.0) # 2*2 + 3 = 7

        # d/dy(sin(y) * y) = cos(y)*y + sin(y)*1
        derivative_ast2 = self.analyzer.differentiate_expression("sin(y) * y", "y")
        self.assertEqual(str(derivative_ast2), "cos(y)*y+sin(y)")
        self.assertAlmostEqual(derivative_ast2.evaluate({"y": math.pi/2}), math.cos(math.pi/2) * (math.pi/2) + math.sin(math.pi/2) * 1, places=7)
        # 0 * (pi/2) + 1 * 1 = 1

    def test_differentiate_expression_unsupported(self):
        """Test differentiation for unsupported expression types (e.g., f(x)^g(x))."""
        with self.assertRaisesRegex(DifferentiationError, "Differentiation not supported for this expression type"):
            self.analyzer.differentiate_expression("x**y", "x")

    def test_differentiate_expression_invalid_var_name(self):
        """Test differentiation with an invalid variable name."""
        with self.assertRaisesRegex(InvalidInputError, "Invalid variable name for differentiation: Variable name cannot be empty."):
            self.analyzer.differentiate_expression("x**2", "")
        with self.assertRaisesRegex(InvalidInputError, "Invalid variable name for differentiation: '1y' is not a valid variable name."):
            self.analyzer.differentiate_expression("x**2", "1y")

    def test_differentiate_expression_empty_string(self):
        """Test differentiation with an empty expression string."""
        with self.assertRaisesRegex(InvalidInputError, "Expression string cannot be empty."):
            self.analyzer.differentiate_expression("", "x")

    def test_differentiate_expression_constant_result(self):
        """Test differentiation resulting in a constant."""
        # d/dx(5) = 0
        deriv = self.analyzer.differentiate_expression("5", "x")
        self.assertEqual(str(deriv), "0")
        self.assertIsInstance(deriv, Number)
        self.assertEqual(deriv.value, 0)

        # d/dx(y) = 0 (if differentiating wrt x)
        deriv = self.analyzer.differentiate_expression("y", "x")
        self.assertEqual(str(deriv), "0")
        self.assertIsInstance(deriv, Number)
        self.assertEqual(deriv.value, 0)

    def test_differentiate_expression_complex_chain_rule(self):
        """Test complex chain rule applications."""
        # d/dx(sin(x^2)) = cos(x^2) * 2*x
        deriv = self.analyzer.differentiate_expression("sin(x**2)", "x")
        self.assertEqual(str(deriv), "cos(x**2)*2*x")
        self.assertAlmostEqual(deriv.evaluate({"x": 1}), math.cos(1) * 2)

        # d/dx(exp(3*x)) = exp(3*x) * 3
        deriv = self.analyzer.differentiate_expression("exp(3*x)", "x")
        self.assertEqual(str(deriv), "exp(3*x)*3")
        self.assertAlmostEqual(deriv.evaluate({"x": 0}), math.exp(0) * 3) # 1 * 3 = 3

        # d/dx(ln(x+1)) = (1/(x+1)) * 1
        deriv = self.analyzer.differentiate_expression("ln(x+1)", "x")
        self.assertEqual(str(deriv), "1/(x+1)")
        self.assertAlmostEqual(deriv.evaluate({"x": 0}), 1.0) # 1/(0+1) = 1

if __name__ == '__main__':
    unittest.main()
