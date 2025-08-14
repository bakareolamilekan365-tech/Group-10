# MATHEMATICAL_ANALYSIS_TOOL/symbolic_analyzer/analyzer.py

# Using absolute imports from the top-level package
from MATHEMATICAL_ANALYSIS_TOOL.expression_parser.lexer import Lexer
from MATHEMATICAL_ANALYSIS_TOOL.expression_parser.parser import Parser
from MATHEMATICAL_ANALYSIS_TOOL.expression_parser.ast_nodes import Expression, Number, Variable
from MATHEMATICAL_ANALYSIS_TOOL.utils.custom_exceptions import InvalidInputError, ParsingError, EvaluationError, DifferentiationError
from MATHEMATICAL_ANALYSIS_TOOL.utils.validation import validate_variable_name, validate_float

class SymbolicAnalyzer:
    """
    A high-level interface for performing mathematical analysis operations
    such as parsing, evaluating, and differentiating symbolic expressions.
    """

    def __init__(self):
        pass

    def parse_expression(self, expression_str: str) -> Expression:
        """
        Parses a mathematical expression string into an Abstract Syntax Tree (AST).
        Args:
            expression_str (str): The string representation of the mathematical expression.
        Returns:
            Expression: The root node of the constructed AST.
        Raises:
            ParsingError: If there's a syntax error or unexpected characters.
        """
        if not isinstance(expression_str, str) or not expression_str.strip():
            raise InvalidInputError("Expression string cannot be empty.")
        
        try:
            lexer = Lexer(expression_str)
            tokens = lexer.tokenize()
            parser = Parser(tokens)
            ast = parser.parse()
            return ast
        except ParsingError as e:
            raise ParsingError(f"Error parsing expression: {e}")
        except Exception as e:
            raise ParsingError(f"An unexpected error occurred during parsing: {e}")

    def evaluate_expression(self, expression_str: str, assignments: dict = None) -> float:
        """
        Parses and numerically evaluates a mathematical expression.
        Args:
            expression_str (str): The string representation of the mathematical expression.
            assignments (dict, optional): A dictionary mapping variable names (str) to their values (float).
                                          Defaults to None, meaning no variables are expected or they have default values.
        Returns:
            float: The numerical result of the expression.
        Raises:
            InvalidInputError: If the expression string is empty or assignments are invalid.
            ParsingError: If there's a syntax error in the expression.
            EvaluationError: If a variable is undefined or other evaluation issues occur.
        """
        if assignments is None:
            assignments = {}

        validated_assignments = {}
        for var_name, value in assignments.items():
            try:
                validated_name = validate_variable_name(var_name)
                validated_value = validate_float(str(value), param_name=f"Value for variable '{var_name}'")
                validated_assignments[validated_name] = validated_value
            except InvalidInputError as e:
                raise InvalidInputError(f"Invalid assignment for variable '{var_name}': {e}")
            except Exception as e:
                raise InvalidInputError(f"An unexpected error occurred validating assignment for '{var_name}': {e}")

        try:
            ast = self.parse_expression(expression_str)
            return ast.evaluate(validated_assignments)
        except ParsingError as e:
            raise ParsingError(f"Error evaluating expression (parsing failed): {e}")
        except ValueError as e:
            raise EvaluationError(f"Error evaluating expression: {e}")
        except ZeroDivisionError as e:
            raise EvaluationError(f"Error evaluating expression: {e}")
        except Exception as e:
            raise EvaluationError(f"An unexpected error occurred during evaluation: {e}")


    def differentiate_expression(self, expression_str: str, var_name: str) -> Expression:
        """
        Parses a mathematical expression and symbolically differentiates it
        with respect to a specified variable.
        Args:
            expression_str (str): The string representation of the mathematical expression.
            var_name (str): The name of the variable to differentiate with respect to.
        Returns:
            Expression: The root node of the AST representing the derivative.
        Raises:
            InvalidInputError: If the expression string or variable name is invalid.
            ParsingError: If there's a syntax error in the expression.
            DifferentiationError: If symbolic differentiation is not possible or encounters an issue.
        """
        if not isinstance(expression_str, str) or not expression_str.strip():
            raise InvalidInputError("Expression string cannot be empty.")
        
        try:
            validated_var_name = validate_variable_name(var_name)
        except InvalidInputError as e:
            raise InvalidInputError(f"Invalid variable name for differentiation: {e}")

        try:
            ast = self.parse_expression(expression_str)
            derivative_ast = ast.differentiate(validated_var_name)
            return derivative_ast.simplify()
        except ParsingError as e:
            raise ParsingError(f"Error differentiating expression (parsing failed): {e}")
        except NotImplementedError as e:
            raise DifferentiationError(f"Differentiation not supported for this expression type: {e}")
        except ValueError as e:
            raise DifferentiationError(f"Error during differentiation: {e}")
        except Exception as e:
            raise DifferentiationError(f"An unexpected error occurred during differentiation: {e}")

