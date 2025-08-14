# MATHEMATICAL_ANALYSIS_TOOL/calculators/numerical_differentiator.py

# Using absolute imports from the top-level package
from utils.custom_exceptions import InvalidInputError, EvaluationError, ParsingError
from symbolic_analyzer.analyzer import SymbolicAnalyzer

class NumericalDifferentiator:
    """
    Provides methods for numerical differentiation (approximating derivatives).
    """
    def __init__(self):
        self.analyzer = SymbolicAnalyzer()

    def forward_difference(self, func_expr_str: str, var_name: str, x: float, h: float = 1e-9) -> float:
        """
        Approximates the derivative of a function at a point x using the forward difference method.
        f'(x) approx (f(x + h) - f(x)) / h

        Args:
            func_expr_str (str): The string representation of the function (e.g., "x**2").
            var_name (str): The variable of differentiation (e.g., "x").
            x (float): The point at which to approximate the derivative.
            h (float): The step size. Must be a small positive number.

        Returns:
            float: The approximate value of the derivative.

        Raises:
            InvalidInputError: If h is not positive.
            EvaluationError: If the function cannot be evaluated.
        """
        if h <= 0:
            raise InvalidInputError("Step size 'h' must be a positive number for forward difference.")

        try:
            fx_plus_h = self.analyzer.evaluate_expression(func_expr_str, {var_name: x + h})
            fx = self.analyzer.evaluate_expression(func_expr_str, {var_name: x})
            return (fx_plus_h - fx) / h
        except (ParsingError, EvaluationError) as e:
            raise EvaluationError(f"Error evaluating function for numerical differentiation: {e}")

    def backward_difference(self, func_expr_str: str, var_name: str, x: float, h: float = 1e-9) -> float:
        """
        Approximates the derivative of a function at a point x using the backward difference method.
        f'(x) approx (f(x) - f(x - h)) / h

        Args:
            func_expr_str (str): The string representation of the function.
            var_name (str): The variable of differentiation.
            x (float): The point at which to approximate the derivative.
            h (float): The step size. Must be a small positive number.

        Returns:
            float: The approximate value of the derivative.

        Raises:
            InvalidInputError: If h is not positive.
            EvaluationError: If the function cannot be evaluated.
        """
        if h <= 0:
            raise InvalidInputError("Step size 'h' must be a positive number for backward difference.")

        try:
            fx = self.analyzer.evaluate_expression(func_expr_str, {var_name: x})
            fx_minus_h = self.analyzer.evaluate_expression(func_expr_str, {var_name: x - h})
            return (fx - fx_minus_h) / h
        except (ParsingError, EvaluationError) as e:
            raise EvaluationError(f"Error evaluating function for numerical differentiation: {e}")

    def central_difference(self, func_expr_str: str, var_name: str, x: float, h: float = 1e-9) -> float:
        """
        Approximates the derivative of a function at a point x using the central difference method.
        f'(x) approx (f(x + h) - f(x - h)) / (2 * h)

        Args:
            func_expr_str (str): The string representation of the function.
            var_name (str): The variable of differentiation.
            x (float): The point at which to approximate the derivative.
            h (float): The step size. Must be a small positive number.

        Returns:
            float: The approximate value of the derivative.

        Raises:
            InvalidInputError: If h is not positive.
            EvaluationError: If the function cannot be evaluated.
        """
        if h <= 0:
            raise InvalidInputError("Step size 'h' must be a positive number for central difference.")

        try:
            fx_plus_h = self.analyzer.evaluate_expression(func_expr_str, {var_name: x + h})
            fx_minus_h = self.analyzer.evaluate_expression(func_expr_str, {var_name: x - h})
            return (fx_plus_h - fx_minus_h) / (2 * h)
        except (ParsingError, EvaluationError) as e:
            raise EvaluationError(f"Error evaluating function for numerical differentiation: {e}")

