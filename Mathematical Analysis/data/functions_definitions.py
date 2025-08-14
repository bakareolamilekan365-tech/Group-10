# MATHEMATICAL_ANALYSIS_TOOL/data/function_definitions.py

import math
# Using absolute imports from the top-level package
from expression_parser.ast_nodes import Number, Variable, Sine, Cosine, Tangent, Exponential, Logarithm, Power, Multiplication, Addition, Division, Subtraction
from utils.custom_exceptions import InvalidInputError

class FunctionDefinitions:
    """
    Manages definitions of common mathematical constants and functions.
    This class can be extended to include more complex pre-defined functions
    or custom user-defined functions.
    """
    
    # Pre-defined constants as AST Number nodes for direct use in evaluation
    CONSTANTS = {
        "pi": Number(math.pi),
        "e": Number(math.e),
    }

    # Mapping of function names (str) to their AST node classes
    # These are typically handled by the parser's _atom method, but can be
    # exposed here for reference or future extensibility.
    UNARY_FUNCTIONS = {
        "sin": Sine,
        "cos": Cosine,
        "tan": Tangent,
        "exp": Exponential,
        "ln": Logarithm,
    }

    @staticmethod
    def get_constant_value(name: str):
        """
        Retrieves the AST Number node for a pre-defined constant.
        Args:
            name (str): The name of the constant (e.g., "pi", "e").
        Returns:
            Number: The AST Number node representing the constant's value.
        Raises:
            InvalidInputError: If the constant is not defined.
        """
        constant_node = FunctionDefinitions.CONSTANTS.get(name.lower())
        if constant_node is None:
            raise InvalidInputError(f"Constant '{name}' is not defined.")
        return constant_node

    @staticmethod
    def get_unary_function_class(name: str):
        """
        Retrieves the AST class for a pre-defined unary function.
        Args:
            name (str): The name of the function (e.g., "sin", "cos").
        Returns:
            type: The AST class for the function (e.g., Sine, Cosine).
        Raises:
            InvalidInputError: If the function is not defined.
        """
        func_class = FunctionDefinitions.UNARY_FUNCTIONS.get(name.lower())
        if func_class is None:
            raise InvalidInputError(f"Unary function '{name}' is not defined.")
        return func_class

    # Example of a more complex pre-defined function (could be built from AST nodes)
    @staticmethod
    def get_quadratic_formula(a_val, b_val, c_val, variable_name='x'):
        """
        Returns an AST representation of the quadratic formula for ax^2 + bx + c = 0.
        Note: This returns the expression for one root, not a solver.
        For a solver, you'd evaluate the expression.
        """
        # (-b + sqrt(b^2 - 4ac)) / (2a)
        # sqrt(X) can be represented as X**(1/2)
        
        a_node = Number(a_val)
        b_node = Number(b_val)
        c_node = Number(c_val)
        
        # b^2
        b_squared = Power(b_node, Number(2))
        
        # 4ac
        four_ac = Multiplication(Number(4), Multiplication(a_node, c_node))
        
        # b^2 - 4ac
        discriminant = Subtraction(b_squared, four_ac)
        
        # sqrt(discriminant)
        sqrt_discriminant = Power(discriminant, Number(0.5))
        
        # -b
        neg_b = Multiplication(Number(-1), b_node)
        
        # -b + sqrt(discriminant)
        numerator = Addition(neg_b, sqrt_discriminant)
        
        # 2a
        denominator = Multiplication(Number(2), a_node)
        
        # (-b + sqrt(b^2 - 4ac)) / (2a)
        return Division(numerator, denominator)

