# MATHEMATICAL_ANALYSIS_TOOL/tests/test_function_definitions.py

import unittest
import math
# Using absolute imports from the top-level package
from data.function_definitions import FunctionDefinitions
from expression_parser.ast_nodes import Number, Variable, Sine, Cosine, Exponential, Logarithm, Power, Multiplication, Addition, Division, Subtraction
from utils.custom_exceptions import InvalidInputError

class TestFunctionDefinitions(unittest.TestCase):

    def test_get_constant_value_pi(self):
        """Test retrieving the value of pi."""
        pi_node = FunctionDefinitions.get_constant_value("pi")
        self.assertIsInstance(pi_node, Number)
        self.assertAlmostEqual(pi_node.value, math.pi)

    def test_get_constant_value_e(self):
        """Test retrieving the value of e."""
        e_node = FunctionDefinitions.get_constant_value("e")
        self.assertIsInstance(e_node, Number)
        self.assertAlmostEqual(e_node.value, math.e)

    def test_get_constant_value_case_insensitivity(self):
        """Test retrieving constants with different casing."""
        self.assertAlmostEqual(FunctionDefinitions.get_constant_value("PI").value, math.pi)
        self.assertAlmostEqual(FunctionDefinitions.get_constant_value("E").value, math.e)

    def test_get_constant_value_undefined(self):
        """Test retrieving an undefined constant."""
        with self.assertRaisesRegex(InvalidInputError, "Constant 'xyz' is not defined."):
            FunctionDefinitions.get_constant_value("xyz")

    def test_get_unary_function_class_sin(self):
        """Test retrieving Sine function class."""
        sin_class = FunctionDefinitions.get_unary_function_class("sin")
        self.assertEqual(sin_class, Sine)
        self.assertIsInstance(sin_class(Variable('x')), Sine)

    def test_get_unary_function_class_cos(self):
        """Test retrieving Cosine function class."""
        cos_class = FunctionDefinitions.get_unary_function_class("cos")
        self.assertEqual(cos_class, Cosine)

    def test_get_unary_function_class_exp(self):
        """Test retrieving Exponential function class."""
        exp_class = FunctionDefinitions.get_unary_function_class("exp")
        self.assertEqual(exp_class, Exponential)

    def test_get_unary_function_class_case_insensitivity(self):
        """Test retrieving function classes with different casing."""
        self.assertEqual(FunctionDefinitions.get_unary_function_class("SIN"), Sine)
        self.assertEqual(FunctionDefinitions.get_unary_function_class("CoS"), Cosine)

    def test_get_unary_function_class_undefined(self):
        """Test retrieving an undefined function class."""
        with self.assertRaisesRegex(InvalidInputError, "Unary function 'log10' is not defined."):
            FunctionDefinitions.get_unary_function_class("log10")

    def test_get_quadratic_formula(self):
        """Test the quadratic formula AST construction."""
        # For x^2 - 5x + 6 = 0, roots are 2 and 3.
        # Let's test for one root: (-b + sqrt(b^2 - 4ac)) / (2a)
        # a=1, b=-5, c=6
        quadratic_expr = FunctionDefinitions.get_quadratic_formula(1, -5, 6)
        
        expected_ast_str = "(-1*-5+((-5)**2-4*1*6)**0.5)/(2*1)"
        self.assertEqual(str(quadratic_expr), expected_ast_str)
        
        self.assertAlmostEqual(quadratic_expr.evaluate({}), 3.0)

        # For x^2 - 4 = 0, roots are 2 and -2.
        # a=1, b=0, c=-4
        quadratic_expr2 = FunctionDefinitions.get_quadratic_formula(1, 0, -4)
        self.assertAlmostEqual(quadratic_expr2.evaluate({}), 2.0)

if __name__ == '__main__':
    unittest.main()
