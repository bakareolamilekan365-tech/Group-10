# MATHEMATICAL_ANALYSIS_TOOL/calculators/numerical_integrator.py

import math
from utils.custom_exceptions import InvalidInputError, EvaluationError, ParsingError # Added ParsingError
from expression_parser.lexer import Lexer
from expression_parser.parser import Parser
from symbolic_analyzer.analyzer import SymbolicAnalyzer # To parse expressions

class NumericalIntegrator:
    """
    Provides methods for numerical integration of functions.
    """
    def __init__(self):
        self.analyzer = SymbolicAnalyzer()

    def _evaluate_function_at_point(self, func_expr_str: str, var_name: str, value: float) -> float:
        """
        Helper to evaluate a function expression at a specific point.
        """
        try:
            return self.analyzer.evaluate_expression(func_expr_str, {var_name: value})
        except (ParsingError, EvaluationError) as e:
            raise EvaluationError(f"Error evaluating function at x={value}: {e}")

    def trapezoidal_rule(self, func_expr_str: str, var_name: str, a: float, b: float, n: int) -> float:
        """
        Approximates the definite integral of a function using the trapezoidal rule.

        Args:
            func_expr_str (str): The string representation of the function to integrate (e.g., "x**2").
            var_name (str): The variable of integration (e.g., "x").
            a (float): The lower limit of integration.
            b (float): The upper limit of integration.
            n (int): The number of trapezoids (intervals). Must be a positive integer.

        Returns:
            float: The approximate value of the definite integral.

        Raises:
            InvalidInputError: If n is not a positive integer or if a >= b.
            EvaluationError: If the function cannot be evaluated at points within the range.
        """
        if not isinstance(n, int) or n <= 0:
            raise InvalidInputError("Number of intervals 'n' must be a positive integer.")
        if a >= b:
            raise InvalidInputError("Lower limit 'a' must be less than upper limit 'b'.")

        h = (b - a) / n
        integral_sum = 0.5 * (self._evaluate_function_at_point(func_expr_str, var_name, a) + \
                              self._evaluate_function_at_point(func_expr_str, var_name, b))

        for i in range(1, n):
            x_i = a + i * h
            integral_sum += self._evaluate_function_at_point(func_expr_str, var_name, x_i)

        return h * integral_sum

    def simpsons_rule(self, func_expr_str: str, var_name: str, a: float, b: float, n: int) -> float:
        """
        Approximates the definite integral of a function using Simpson's rule.
        Note: n must be an even positive integer.

        Args:
            func_expr_str (str): The string representation of the function to integrate.
            var_name (str): The variable of integration.
            a (float): The lower limit of integration.
            b (float): The upper limit of integration.
            n (int): The number of subintervals. Must be an even positive integer.

        Returns:
            float: The approximate value of the definite integral.

        Raises:
            InvalidInputError: If n is not an even positive integer or if a >= b.
            EvaluationError: If the function cannot be evaluated at points within the range.
        """
        if not isinstance(n, int) or n <= 0 or n % 2 != 0:
            raise InvalidInputError("Number of subintervals 'n' for Simpson's rule must be a positive, even integer.")
        if a >= b:
            raise InvalidInputError("Lower limit 'a' must be less than upper limit 'b'.")

        h = (b - a) / n
        integral_sum = self._evaluate_function_at_point(func_expr_str, var_name, a) + \
                       self._evaluate_function_at_point(func_expr_str, var_name, b)

        for i in range(1, n):
            x_i = a + i * h
            if i % 2 == 0:  # Even index
                integral_sum += 2 * self._evaluate_function_at_point(func_expr_str, var_name, x_i)
            else:  # Odd index
                integral_sum += 4 * self._evaluate_function_at_point(func_expr_str, var_name, x_i)

        # MATHEMATICAL_ANALYSIS_TOOL/calculators/numerical_integrator.py

import math
# Using absolute imports from the top-level package
from utils.custom_exceptions import InvalidInputError, EvaluationError, ParsingError
from expression_parser.lexer import Lexer
from MATH.expression_parser.parser import Parser
from symbolic_analyzer.analyzer import SymbolicAnalyzer

class NumericalIntegrator:
    """
    Provides methods for numerical integration of functions.
    """
    def __init__(self):
        self.analyzer = SymbolicAnalyzer()

    def _evaluate_function_at_point(self, func_expr_str: str, var_name: str, value: float) -> float:
        """
        Helper to evaluate a function expression at a specific point.
        """
        try:
            return self.analyzer.evaluate_expression(func_expr_str, {var_name: value})
        except (ParsingError, EvaluationError) as e:
            raise EvaluationError(f"Error evaluating function at x={value}: {e}")

    def trapezoidal_rule(self, func_expr_str: str, var_name: str, a: float, b: float, n: int) -> float:
        """
        Approximates the definite integral of a function using the trapezoidal rule.

        Args:
            func_expr_str (str): The string representation of the function to integrate (e.g., "x**2").
            var_name (str): The variable of integration (e.g., "x").
            a (float): The lower limit of integration.
            b (float): The upper limit of integration.
            n (int): The number of trapezoids (intervals). Must be a positive integer.

        Returns:
            float: The approximate value of the definite integral.

        Raises:
            InvalidInputError: If n is not a positive integer or if a >= b.
            EvaluationError: If the function cannot be evaluated at points within the range.
        """
        if not isinstance(n, int) or n <= 0:
            raise InvalidInputError("Number of intervals 'n' must be a positive integer.")
        if a >= b:
            raise InvalidInputError("Lower limit 'a' must be less than upper limit 'b'.")

        h = (b - a) / n
        integral_sum = 0.5 * (self._evaluate_function_at_point(func_expr_str, var_name, a) + \
                              self._evaluate_function_at_point(func_expr_str, var_name, b))

        for i in range(1, n):
            x_i = a + i * h
            integral_sum += self._evaluate_function_at_point(func_expr_str, var_name, x_i)

        return h * integral_sum

    def simpsons_rule(self, func_expr_str: str, var_name: str, a: float, b: float, n: int) -> float:
        """
        Approximates the definite integral of a function using Simpson's rule.
        Note: n must be an even positive integer.

        Args:
            func_expr_str (str): The string representation of the function to integrate.
            var_name (str): The variable of integration.
            a (float): The lower limit of integration.
            b (float): The upper limit of integration.
            n (int): The number of subintervals. Must be an even positive integer.

        Returns:
            float: The approximate value of the definite integral.

        Raises:
            InvalidInputError: If n is not an even positive integer or if a >= b.
            EvaluationError: If the function cannot be evaluated at points within the range.
        """
        if not isinstance(n, int) or n <= 0 or n % 2 != 0:
            raise InvalidInputError("Number of subintervals 'n' for Simpson's rule must be a positive, even integer.")
        if a >= b:
            raise InvalidInputError("Lower limit 'a' must be less than upper limit 'b'.")

        h = (b - a) / n
        integral_sum = self._evaluate_function_at_point(func_expr_str, var_name, a) + \
                       self._evaluate_function_at_point(func_expr_str, var_name, b)

        for i in range(1, n):
            x_i = a + i * h
            if i % 2 == 0:  # Even index
                integral_sum += 2 * self._evaluate_function_at_point(func_expr_str, var_name, x_i)
            else:  # Odd index
                integral_sum += 4 * self._evaluate_function_at_point(func_expr_str, var_name, x_i)

        return (h / 3) * integral_sum

return (h / 3) * integral_sum

