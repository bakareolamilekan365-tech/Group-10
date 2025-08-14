# MATHEMATICAL_ANALYSIS_TOOL/expression_parser/lexer.py

import re
# Using absolute imports from the top-level package
from utils.custom_exceptions import ParsingError

class Token:
    """Represents a token in the input expression."""
    def __init__(self, type: str, value: str):
        self.type = type
        self.value = value

    def __repr__(self):
        return f"Token({self.type!r}, {self.value!r})"

    def __eq__(self, other):
        if not isinstance(other, Token):
            return NotImplemented
        return self.type == other.type and self.value == other.value

    def __hash__(self):
        return hash((self.type, self.value))


class Lexer:
    """
    Performs lexical analysis on a mathematical expression string,
    converting it into a stream of tokens.
    """
    def __init__(self, text: str):
        self.text = text
        self.pos = 0
        self.current_char = self.text[self.pos] if self.text else None
        self.tokens = []

        # Define token patterns using regular expressions
        # CRITICAL ORDER: More specific patterns (like **) must come before more general ones (like *).
        self.token_patterns = [
            ('NUMBER', r'\d+(\.\d*)?([eE][+-]?\d+)?'), # Handles integers, floats, scientific notation
            ('VARIABLE', r'[a-zA-Z_][a-zA-Z0-9_]*'),   # Variables (e.g., x, y, var_1)
            ('POWER', r'\*\*'), # Power operator (e.g., x**2) - MUST BE BEFORE MULTIPLY
            ('PLUS', r'\+'),
            ('MINUS', r'\-'),
            ('MULTIPLY', r'\*'),
            ('DIVIDE', r'\/'),
            ('LPAREN', r'\('),
            ('RPAREN', r'\)'),
            ('COMMA', r','), # For function arguments or multiple expressions
        ]

        # Compile regex patterns for efficiency
        self.token_regex = re.compile('|'.join(f'(?P<{name}>{pattern})' for name, pattern in self.token_patterns))

    def _advance(self):
        """Moves the pointer to the next character in the input string."""
        self.pos += 1
        if self.pos < len(self.text):
            self.current_char = self.text[self.pos]
        else:
            self.current_char = None # End of input

    def _skip_whitespace(self):
        """Skips any whitespace characters."""
        while self.current_char is not None and self.current_char.isspace():
            self._advance()

    def tokenize(self) -> list[Token]:
        """
        Tokenizes the input string and returns a list of Token objects.
        Raises:
            ParsingError: If an unexpected character is encountered.
        """
        self.tokens = []
        while self.pos < len(self.text):
            self._skip_whitespace()
            if self.current_char is None:
                break # End of input after skipping whitespace

            match = self.token_regex.match(self.text, self.pos)
            if match:
                token_type = match.lastgroup
                token_value = match.group(token_type)
                self.tokens.append(Token(token_type, token_value))
                self.pos = match.end()
                self.current_char = self.text[self.pos] if self.pos < len(self.text) else None
            else:
                raise ParsingError(f"Unexpected character '{self.current_char}' at position {self.pos}")
        
        # Add an EOF token to signify the end of the token stream
        self.tokens.append(Token('EOF', ''))
        return self.tokens

