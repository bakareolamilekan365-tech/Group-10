# mathematical_analysis_tool/tests/test_parser.py

import unittest
from expression_parser.lexer import Lexer, Token
from parser import Parser
from expression_parser.ast_nodes import (
    Number, Variable, Addition, Subtraction, Multiplication, Division, Power,
    Sine, Cosine, Tangent, Exponential, Logarithm
)
from utils.custom_exceptions import ParsingError
import math # Import math for pi and e in evaluation tests

class TestParser(unittest.TestCase):

    def _parse_and_check_str(self, expression_str: str, expected_ast_str: str):
        """Helper to tokenize, parse, and check the string representation of the resulting AST."""
        lexer = Lexer(expression_str)
        tokens = lexer.tokenize()
        parser = Parser(tokens)
        ast = parser.parse()
        self.assertEqual(str(ast), expected_ast_str)

    def _parse_and_check_eval(self, expression_str: str, assignment: dict, expected_value: float, places=7):
        """Helper to tokenize, parse, and check the evaluation of the resulting AST."""
        lexer = Lexer(expression_str)
        tokens = lexer.tokenize()
        parser = Parser(tokens)
        ast = parser.parse()
        self.assertAlmostEqual(ast.evaluate(assignment), expected_value, places=places)

    def test_number(self):
        """Test parsing a single number."""
        self._parse_and_check_str("123", "123")
        self._parse_and_check_str("3.14", "3.14")
        self._parse_and_check_str("0", "0")
        self._parse_and_check_str("1e5", "100000") # Scientific notation

    def test_variable(self):
        """Test parsing a single variable."""
        self._parse_and_check_str("x", "x")
        self._parse_and_check_str("my_var", "my_var")

    def test_addition_subtraction(self):
        """Test parsing addition and subtraction with correct precedence."""
        self._parse_and_check_str("1 + 2 - 3", "1+2-3")
        self._parse_and_check_str("x - y + z", "x-y+z")
        self._parse_and_check_eval("10 + 5 - 2", {}, 13)

    def test_multiplication_division(self):
        """Test parsing multiplication and division with correct precedence."""
        self._parse_and_check_str("2 * 3 / 4", "2*3/4")
        self._parse_and_check_str("a / b * c", "a/b*c")
        self._parse_and_check_eval("10 * 5 / 2", {}, 25)

    def test_precedence_arithmetic(self):
        """Test mixed arithmetic operations respecting precedence."""
        self._parse_and_check_str("1 + 2 * 3", "1+2*3")
        self._parse_and_check_str("1 * 2 + 3", "1*2+3")
        self._parse_and_check_str("10 - 4 / 2", "10-4/2")
        self._parse_and_check_str("x * y + z / w", "x*y+z/w")
        self._parse_and_check_eval("1 + 2 * 3", {}, 7) # 1 + 6 = 7
        self._parse_and_check_eval("10 - 4 / 2", {}, 8) # 10 - 2 = 8

    def test_parentheses(self):
        """Test parsing expressions with parentheses."""
        self._parse_and_check_str("(1 + 2) * 3", "(1+2)*3")
        self._parse_and_check_str("1 * (2 + 3)", "1*(2+3)")
        self._parse_and_check_str("((x))", "x") # Redundant parentheses
        self._parse_and_check_eval("(10 + 5) / 3", {}, 5)

    def test_power(self):
        """Test parsing power operator with right-associativity."""
        self._parse_and_check_str("x ** 2", "x**2")
        self._parse_and_check_str("2 ** x", "2**x")
        self._parse_and_check_str("x ** y ** z", "x**(y**z)") # Right-associativity
        self._parse_and_check_str("(x ** y) ** z", "(x**y)**z") # Explicit left grouping
        self._parse_and_check_eval("2 ** 3", {}, 8)
        self._parse_and_check_eval("2 ** 3 ** 2", {}, 512) # 2 ** (3**2) = 2 ** 9 = 512
        self._parse_and_check_eval("(2 ** 3) ** 2", {}, 64) # (2**3)**2 = 8**2 = 64

    def test_unary_minus(self):
        """Test parsing unary minus."""
        self._parse_and_check_str("-5", "-5")
        self._parse_and_check_str("-(x + 2)", "-(x+2)") # Unary minus on an expression
        self._parse_and_check_str("x + -y", "x+-y")
        self._parse_and_check_eval("-10", {}, -10)
        self._parse_and_check_eval("5 + -3", {}, 2)
        self._parse_and_check_eval("-(2 * 3)", {}, -6)

    def test_functions(self):
        """Test parsing unary functions."""
        self._parse_and_check_str("sin(x)", "sin(x)")
        self._parse_and_check_str("cos(y + 1)", "cos(y+1)")
        self._parse_and_check_str("tan(z / 2)", "tan(z/2)")
        self._parse_and_check_str("exp(x**2)", "exp(x**2)")
        self._parse_and_check_str("ln(3*x)", "ln(3*x)")
        self._parse_and_check_eval("sin(0)", {}, 0)
        self._parse_and_check_eval("cos(pi)", {"pi": math.pi}, -1)
        self._parse_and_check_eval("exp(1)", {}, math.e)

    def test_nested_expressions(self):
        """Test parsing complex nested expressions."""
        expr1 = "sin(x) + cos(y) * (z - 1)**2 / exp(w)"
        expected_str1 = "sin(x)+cos(y)*(z-1)**2/exp(w)"
        self._parse_and_check_str(expr1, expected_str1)

        expr2 = "3 * (x + sin(y)) - (z / 2)**exp(a)"
        expected_str2 = "3*(x+sin(y))-(z/2)**exp(a)"
        self._parse_and_check_str(expr2, expected_str2)

        self._parse_and_check_eval("sin(pi/2) + 2*cos(pi)", {"pi": math.pi}, 1 + 2*(-1), places=7) # 1 - 2 = -1

    def test_parsing_errors(self):
        """Test parser raising ParsingError for invalid syntax."""
        with self.assertRaisesRegex(ParsingError, "Unexpected token"):
            self._parse_and_check_str("1 +", "") # Missing operand

        with self.assertRaisesRegex(ParsingError, "Expected token type 'RPAREN'"):
            self._parse_and_check_str("(1 + 2", "") # Missing closing parenthesis

        with self.assertRaisesRegex(ParsingError, "Unexpected token"):
            self._parse_and_check_str("x y", "") # Missing operator between variables

        with self.assertRaisesRegex(ParsingError, "Unexpected token"):
            self._parse_and_check_str("sin(x", "") # Missing closing paren for function

        with self.assertRaisesRegex(ParsingError, "Unexpected token"):
            self._parse_and_check_str("1 + 2 +", "") # Trailing operator

        with self.assertRaisesRegex(ParsingError, "Unexpected token"):
            self._parse_and_check_str("x**", "") # Trailing power operator

        with self.assertRaisesRegex(ParsingError, "Unexpected token"):
            # Should fail because 'EOF' is expected after the expression
            lexer = Lexer("1 + 2 extra_stuff")
            tokens = lexer.tokenize()
            parser = Parser(tokens)
            parser.parse()

if __name__ == '__main__':
    unittest.main()
