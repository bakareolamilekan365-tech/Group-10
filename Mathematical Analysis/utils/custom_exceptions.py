# mathematical_analysis_tool/utils/custom_exceptions.py

class MathematicalAnalysisError(Exception):
    """Base exception for all errors in the Mathematical Analysis Tool."""
    pass

class InvalidInputError(MathematicalAnalysisError):
    """Raised when user input is invalid or improperly formatted."""
    pass

class ParsingError(MathematicalAnalysisError):
    """Raised when there is an error parsing a mathematical expression."""
    pass

class EvaluationError(MathematicalAnalysisError):
    """Raised when there is an error evaluating an expression (e.g., undefined variable)."""
    pass

class DifferentiationError(MathematicalAnalysisError):
    """Raised when there is an error during symbolic differentiation."""
    pass

class PlottingError(MathematicalAnalysisError):
    """Raised when there is an error during plotting."""
    pass
