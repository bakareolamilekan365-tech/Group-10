# MATHEMATICAL_ANALYSIS_TOOL/tests/test_validation.py

import unittest
import math
# Using absolute imports from the top-level package for tests
from utils.validation import (
    validate_float, validate_integer, validate_positive_number,
    validate_non_negative_number, validate_range, validate_variable_name,
    RESERVED_NAMES # Import RESERVED_NAMES to test against it
)
from utils.custom_exceptions import InvalidInputError

class TestValidation(unittest.TestCase):

    # --- validate_float tests ---
    def test_validate_float_valid(self):
        """Test valid float strings."""
        self.assertEqual(validate_float("123"), 123.0)
        self.assertEqual(validate_float("123.45"), 123.45)
        self.assertEqual(validate_float("-10.5"), -10.5)
        self.assertEqual(validate_float("0"), 0.0)
        self.assertEqual(validate_float("1e-3"), 0.001)
        self.assertEqual(validate_float("1.23e+5"), 123000.0)

    def test_validate_float_invalid(self):
        """Test invalid float strings raise InvalidInputError."""
        with self.assertRaisesRegex(InvalidInputError, "must be a valid number"):
            validate_float("abc")
        with self.assertRaisesRegex(InvalidInputError, "must be a valid number"):
            validate_float("1.2.3")
        with self.assertRaisesRegex(InvalidInputError, "must be a valid number"):
            validate_float("")
        with self.assertRaisesRegex(InvalidInputError, "must be a valid number"):
            validate_float(" ")

    # --- validate_integer tests ---
    def test_validate_integer_valid(self):
        """Test valid integer strings."""
        self.assertEqual(validate_integer("123"), 123)
        self.assertEqual(validate_integer("-10"), -10)
        self.assertEqual(validate_integer("0"), 0)
        self.assertEqual(validate_integer("1000000"), 1000000)
        self.assertEqual(validate_integer("1e2"), 100) # Scientific notation representing an integer

    def test_validate_integer_invalid(self):
        """Test invalid integer strings raise InvalidInputError."""
        with self.assertRaisesRegex(InvalidInputError, "must be a valid integer"):
            validate_integer("123.45") # Float
        with self.assertRaisesRegex(InvalidInputError, "must be a valid integer"):
            validate_integer("abc")
        with self.assertRaisesRegex(InvalidInputError, "must be a valid integer"):
            validate_integer("1.0") # Explicit float with .0 should be rejected by new logic
        with self.assertRaisesRegex(InvalidInputError, "must be a valid integer"):
            validate_integer("")
        with self.assertRaisesRegex(InvalidInputError, "must be a valid integer"):
            validate_integer(" ")
        with self.assertRaisesRegex(InvalidInputError, "must be a valid integer"):
            validate_integer("1e-2") # Not an integer (0.01)

    # --- validate_positive_number tests ---
    def test_validate_positive_number_valid(self):
        """Test valid positive numbers."""
        self.assertEqual(validate_positive_number(10.0), 10.0)
        self.assertEqual(validate_positive_number(0.001), 0.001)
        self.assertEqual(validate_positive_number(1), 1.0)

    def test_validate_positive_number_invalid(self):
        """Test invalid positive numbers raise InvalidInputError."""
        with self.assertRaisesRegex(InvalidInputError, "must be a positive number"):
            validate_positive_number(0)
        with self.assertRaisesRegex(InvalidInputError, "must be a positive number"):
            validate_positive_number(-5.0)

    # --- validate_non_negative_number tests ---
    def test_validate_non_negative_number_valid(self):
        """Test valid non-negative numbers."""
        self.assertEqual(validate_non_negative_number(10.0), 10.0)
        self.assertEqual(validate_non_negative_number(0.0), 0.0)
        self.assertEqual(validate_non_negative_number(1), 1.0)

    def test_validate_non_negative_number_invalid(self):
        """Test invalid non-negative numbers raise InvalidInputError."""
        with self.assertRaisesRegex(InvalidInputError, "must be a non-negative number"):
            validate_non_negative_number(-0.001)
        with self.assertRaisesRegex(InvalidInputError, "must be a non-negative number"):
            validate_non_negative_number(-100)

    # --- validate_range tests ---
    def test_validate_range_valid(self):
        """Test numbers within a valid range."""
        self.assertEqual(validate_range(5.0, 0, 10), 5.0)
        self.assertEqual(validate_range(0.0, 0, 10), 0.0) # Inclusive min
        self.assertEqual(validate_range(10.0, 0, 10), 10.0) # Inclusive max
        self.assertEqual(validate_range(-5.0, -10, 0), -5.0)
        self.assertEqual(validate_range(1.0, 1, 1), 1.0) # Single point range

    def test_validate_range_invalid(self):
        """Test numbers outside a valid range raise InvalidInputError."""
        with self.assertRaisesRegex(InvalidInputError, "must be between 0 and 10"):
            validate_range(-1.0, 0, 10)
        with self.assertRaisesRegex(InvalidInputError, "must be between 0 and 10"):
            validate_range(10.001, 0, 10)
        with self.assertRaisesRegex(InvalidInputError, "must be between 5 and 10"):
            validate_range(4.99, 5, 10)

    # --- validate_variable_name tests ---
    def test_validate_variable_name_valid(self):
        """Test valid variable names."""
        self.assertEqual(validate_variable_name("x"), "x")
        self.assertEqual(validate_variable_name("my_var"), "my_var")
        self.assertEqual(validate_variable_name("X123"), "X123")
        self.assertEqual(validate_variable_name("_underscore_var"), "_underscore_var")
        self.assertEqual(validate_variable_name("pi"), "pi") # Now allowed
        self.assertEqual(validate_variable_name("e"), "e")   # Now allowed

    def test_validate_variable_name_invalid_format(self):
        """Test invalid variable name formats."""
        with self.assertRaisesRegex(InvalidInputError, "Variable name cannot be empty."):
            validate_variable_name("")
        with self.assertRaisesRegex(InvalidInputError, "is not a valid variable name."):
            validate_variable_name("1var") # Starts with digit
        with self.assertRaisesRegex(InvalidInputError, "is not a valid variable name."):
            validate_variable_name("my-var") # Contains hyphen
        with self.assertRaisesRegex(InvalidInputError, "is not a valid variable name."):
            validate_variable_name("var name") # Contains space
        with self.assertRaisesRegex(InvalidInputError, "is not a valid variable name."):
            validate_variable_name("x*y") # Contains operator

    def test_validate_variable_name_reserved(self):
        """Test variable names that are reserved keywords/functions."""
        # These should still be rejected as variable names
        self.assertIn("sin", RESERVED_NAMES)
        with self.assertRaisesRegex(InvalidInputError, "'sin' is a reserved keyword or function name and cannot be used as a variable."):
            validate_variable_name("sin")
        with self.assertRaisesRegex(InvalidInputError, "'cos' is a reserved keyword or function name and cannot be used as a variable."):
            validate_variable_name("cos")
        with self.assertRaisesRegex(InvalidInputError, "'exp' is a reserved keyword or function name and cannot be used as a variable."):
            validate_variable_name("exp")

if __name__ == '__main__':
    unittest.main()
