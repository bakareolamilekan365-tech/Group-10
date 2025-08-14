# mathematical_analysis_tool/tests/test_custom_exceptions.py

import unittest
from utils.custom_exceptions import (
    MathematicalAnalysisError, InvalidInputError, ParsingError,
    EvaluationError, DifferentiationError, PlottingError
)

class TestCustomExceptions(unittest.TestCase):

    def test_base_exception(self):
        """Test the base MathematicalAnalysisError."""
        with self.assertRaises(MathematicalAnalysisError) as cm:
            raise MathematicalAnalysisError("Base error message")
        self.assertEqual(str(cm.exception), "Base error message")

    def test_invalid_input_error(self):
        """Test InvalidInputError."""
        with self.assertRaises(InvalidInputError) as cm:
            raise InvalidInputError("Invalid input provided.")
        self.assertEqual(str(cm.exception), "Invalid input provided.")
        self.assertIsInstance(cm.exception, MathematicalAnalysisError)

    def test_parsing_error(self):
        """Test ParsingError."""
        with self.assertRaises(ParsingError) as cm:
            raise ParsingError("Syntax error in expression.")
        self.assertEqual(str(cm.exception), "Syntax error in expression.")
        self.assertIsInstance(cm.exception, MathematicalAnalysisError)

    def test_evaluation_error(self):
        """Test EvaluationError."""
        with self.assertRaises(EvaluationError) as cm:
            raise EvaluationError("Variable not assigned.")
        self.assertEqual(str(cm.exception), "Variable not assigned.")
        self.assertIsInstance(cm.exception, MathematicalAnalysisError)

    def test_differentiation_error(self):
        """Test DifferentiationError."""
        with self.assertRaises(DifferentiationError) as cm:
            raise DifferentiationError("Cannot differentiate this function.")
        self.assertEqual(str(cm.exception), "Cannot differentiate this function.")
        self.assertIsInstance(cm.exception, MathematicalAnalysisError)

    def test_plotting_error(self):
        """Test PlottingError."""
        with self.assertRaises(PlottingError) as cm:
            raise PlottingError("Plotting range invalid.")
        self.assertEqual(str(cm.exception), "Plotting range invalid.")
        self.assertIsInstance(cm.exception, MathematicalAnalysisError)

if __name__ == '__main__':
    unittest.main()
