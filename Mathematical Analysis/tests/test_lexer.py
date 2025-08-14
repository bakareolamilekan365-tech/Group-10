# MATHEMATICAL_ANALYSIS_TOOL/tests/test_lexer.py

import unittest
# Using absolute imports from the top-level package
from expression_parser.lexer import Lexer, Token
from utils.custom_exceptions import ParsingError

class TestLexer(unittest.TestCase):

    def test_empty_string(self):
        """Test tokenizing an empty string."""
        lexer = Lexer("")
        tokens = lexer.tokenize()
        self.assertEqual(tokens, [Token('EOF', '')])

    def test_numbers(self):
        """Test tokenizing various numbers."""
        lexer = Lexer("123 4.56 0.7 8. 9e10 1.2e-3")
        tokens = lexer.tokenize()
        expected_tokens = [
            Token('NUMBER', '123'),
            Token('NUMBER', '4.56'),
            Token('NUMBER', '0.7'),
            Token('NUMBER', '8.'),
            Token('NUMBER', '9e10'),
            Token('NUMBER', '1.2e-3'),
            Token('EOF', '')
        ]
        self.assertEqual(tokens, expected_tokens)

    def test_variables(self):
        """Test tokenizing various numbers."""
        lexer = Lexer("x y_1 alpha BETA")
        tokens = lexer.tokenize()
        expected_tokens = [
            Token('VARIABLE', 'x'),
            Token('VARIABLE', 'y_1'),
            Token('VARIABLE', 'alpha'),
            Token('VARIABLE', 'BETA'),
            Token('EOF', '')
        ]
        self.assertEqual(tokens, expected_tokens)

    def test_operators(self):
        """Test tokenizing operators."""
        lexer = Lexer("+-*/**")
        tokens = lexer.tokenize()
        expected_tokens = [
            Token('PLUS', '+'),
            Token('MINUS', '-'),
            Token('MULTIPLY', '*'),
            Token('DIVIDE', '/'),
            Token('POWER', '**'),
            Token('EOF', '')
        ]
        self.assertEqual(tokens, expected_tokens)

    def test_parentheses_and_comma(self):
        """Test tokenizing parentheses and comma."""
        lexer = Lexer("() ,")
        tokens = lexer.tokenize()
        expected_tokens = [
            Token('LPAREN', '('),
            Token('RPAREN', ')'),
            Token('COMMA', ','),
            Token('EOF', '')
        ]
        self.assertEqual(tokens, expected_tokens)

    def test_mixed_expression(self):
        """Test tokenizing a complex mixed expression."""
        lexer = Lexer("2*x + (y - 3)**z / 4.5")
        tokens = lexer.tokenize()
        expected_tokens = [
            Token('NUMBER', '2'),
            Token('MULTIPLY', '*'),
            Token('VARIABLE', 'x'),
            Token('PLUS', '+'),
            Token('LPAREN', '('),
            Token('VARIABLE', 'y'),
            Token('MINUS', '-'),
            Token('NUMBER', '3'),
            Token('RPAREN', ')'),
            Token('POWER', '**'),
            Token('VARIABLE', 'z'),
            Token('DIVIDE', '/'),
            Token('NUMBER', '4.5'),
            Token('EOF', '')
        ]
        self.assertEqual(tokens, expected_tokens)

    def test_whitespace_handling(self):
        """Test that whitespace is skipped correctly."""
        lexer = Lexer("  1 +   x * ( 2 )  ")
        tokens = lexer.tokenize()
        expected_tokens = [
            Token('NUMBER', '1'),
            Token('PLUS', '+'),
            Token('VARIABLE', 'x'),
            Token('MULTIPLY', '*'),
            Token('LPAREN', '('),
            Token('NUMBER', '2'),
            Token('RPAREN', ')'),
            Token('EOF', '')
        ]
        self.assertEqual(tokens, expected_tokens)

    def test_invalid_character(self):
        """Test lexer raises error for invalid characters."""
        lexer = Lexer("10 + @x")
        with self.assertRaisesRegex(ParsingError, "Unexpected character '@' at position 5"):
            lexer.tokenize()

    def test_function_names_as_variables(self):
        """Test that function names are tokenized as variables."""
        lexer = Lexer("sin(x) + cos(y)")
        tokens = lexer.tokenize()
        expected_tokens = [
            Token('VARIABLE', 'sin'),
            Token('LPAREN', '('),
            Token('VARIABLE', 'x'),
            Token('RPAREN', ')'),
            Token('PLUS', '+'),
            Token('VARIABLE', 'cos'),
            Token('LPAREN', '('),
            Token('VARIABLE', 'y'),
            Token('RPAREN', ')'),
            Token('EOF', '')
        ]
        self.assertEqual(tokens, expected_tokens)

if __name__ == '__main__':
    unittest.main()
