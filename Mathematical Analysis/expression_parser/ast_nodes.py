# MATHEMATICAL_ANALYSIS_TOOL/expression_parser/ast_nodes.py

from abc import ABC, abstractmethod
import math
# Using absolute imports from the top-level package
from utils.custom_exceptions import EvaluationError, DifferentiationError

class Expression(ABC):
    """
    Abstract Base Class for all mathematical expressions.
    Defines the common interface for evaluation, differentiation, simplification, and string representation.
    """

    @abstractmethod
    def evaluate(self, assignment: dict) -> float:
        """
        Numerically evaluates the expression given a dictionary of variable assignments.
        Args:
            assignment (dict): A dictionary mapping variable names (str) to their values (float).
        Returns:
            float: The numerical result of the expression.
        """
        pass

    @abstractmethod
    def differentiate(self, var_name: str):
        """
        Symbolically differentiates the expression with respect to a given variable.
        Returns a new Expression object representing the derivative.
        Args:
            var_name (str): The name of the variable to differentiate with respect to.
        Returns:
            Expression: A new Expression object representing the derivative.
        """
        pass

    @abstractmethod
    def simplify(self):
        """
        Simplifies the expression. Returns a new, simplified Expression object.
        This method is crucial for making symbolic differentiation results more readable.
        """
        pass

    @abstractmethod
    def __str__(self) -> str:
        """
        Returns a string representation of the expression.
        """
        pass

    def __repr__(self) -> str:
        """
        Returns a developer-friendly representation of the expression.
        """
        return self.__str__()


class Number(Expression):
    """Represents a numerical constant in an expression."""
    def __init__(self, value: float):
        if not isinstance(value, (int, float)):
            raise TypeError("Number value must be an int or float.")
        self.value = float(value) # Ensure it's a float for consistent math

    def evaluate(self, assignment: dict) -> float:
        """Evaluates the number (returns its value)."""
        return self.value

    def differentiate(self, var_name: str):
        """The derivative of a constant is 0."""
        return Number(0).simplify() # Always return a simplified zero

    def simplify(self):
        """A number is already in its simplest form."""
        return self

    def __str__(self) -> str:
        """Returns a string representation of the number."""
        # Avoid ".0" for integers for cleaner output
        return str(int(self.value)) if self.value == int(self.value) else str(self.value)

    def __eq__(self, other):
        """Checks for equality with another Number object."""
        if not isinstance(other, Number):
            return NotImplemented
        # Allow for small floating point differences
        return abs(self.value - other.value) < 1e-9

    def __hash__(self):
        """Returns a hash for the Number object."""
        return hash(self.value)


class Variable(Expression):
    """Represents a variable in an expression (e.g., 'x', 'y')."""
    def __init__(self, name: str):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Variable name must be a non-empty string.")
        if not name.isidentifier(): # Python's built-in check for valid identifiers
            raise ValueError(f"'{name}' is not a valid variable name.")
        self.name = name

    def evaluate(self, assignment: dict) -> float:
        """Evaluates the variable by looking up its value in the assignment dictionary."""
        if self.name not in assignment:
            raise ValueError(f"Variable '{self.name}' not found in assignment.")
        return assignment[self.name]

    def differentiate(self, var_name: str):
        """
        The derivative of 'x' with respect to 'x' is 1, otherwise 0.
        """
        return Number(1).simplify() if self.name == var_name else Number(0).simplify()

    def simplify(self):
        """A variable is already in its simplest form."""
        return self

    def __str__(self) -> str:
        """Returns a string representation of the variable name."""
        return self.name

    def __eq__(self, other):
        """Checks for equality with another Variable object."""
        if not isinstance(other, Variable):
            return NotImplemented
        return self.name == other.name

    def __hash__(self):
        """Returns a hash for the Variable object."""
        return hash(self.name)


class BinaryOperation(Expression, ABC):
    """Abstract base class for binary operations (e.g., Addition, Multiplication)."""
    def __init__(self, left: Expression, right: Expression):
        if not isinstance(left, Expression) or not isinstance(right, Expression):
            raise TypeError("Operands of a binary operation must be Expression objects.")
        self.left = left
        self.right = right

    @abstractmethod
    def _operator_symbol(self) -> str:
        """Returns the string symbol for the operator (e.g., '+', '*', '/')."""
        pass

    def __str__(self) -> str:
        """
        Returns a string representation of the binary operation,
        adding parentheses based on operator precedence and associativity rules.
        This ensures the mathematical expression is correctly represented with minimal necessary parentheses.
        """
        left_str = str(self.left)
        right_str = str(self.right)

        current_precedence = self._get_precedence(self)
        is_current_left_associative = self._is_left_associative(self)

        # Handle left operand
        if isinstance(self.left, BinaryOperation):
            left_operand_precedence = self._get_precedence(self.left)
            
            # Parenthesize if left operand has strictly lower precedence
            if left_operand_precedence < current_precedence:
                left_str = f"({left_str})"
            # Parenthesize if left operand has same precedence AND current operator is right-associative (e.g., (A**B)**C)
            elif left_operand_precedence == current_precedence and not is_current_left_associative:
                left_str = f"({left_str})"
            # For left-associative operators of the same precedence, no parens needed for left child
            # (e.g., (A+B)+C -> A+B+C)

        # Handle right operand
        if isinstance(self.right, BinaryOperation):
            right_operand_precedence = self._get_precedence(self.right)
            
            # Parenthesize if right operand has strictly lower precedence
            if right_operand_precedence < current_precedence:
                right_str = f"({right_str})"
            # Parenthesize if right operand has same precedence AND current operator is left-associative
            # (e.g., A-(B+C), A/(B*C))
            # Or if it's the same type of operator but right-associative (e.g. A**(B**C) -> A**B**C, so no parens)
            # The key is to add parens if the right operand's operation would be evaluated *before*
            # the current operation due to associativity rules, or if it's a different operator of same precedence.
            elif right_operand_precedence == current_precedence:
                # If current is left-associative, and right child has same precedence,
                # add parens to right child to preserve left-associativity.
                # Example: A + (B - C) -> A+(B-C)
                # Example: A * (B / C) -> A*(B/C)
                if is_current_left_associative:
                    # Special case for A*B*C vs A*(B*C) - if types are same for * and /, no parens needed
                    if not (isinstance(self, (Multiplication, Division)) and isinstance(self.right, (Multiplication, Division)) and type(self) == type(self.right)):
                        right_str = f"({right_str})"
                # If it's a division and the right operand is a multiplication or division of the same precedence,
                # it needs parentheses to avoid misinterpretation of order (e.g., a/(b*c) vs a/b*c)
                elif isinstance(self, Division) and isinstance(self.right, (Multiplication, Division)):
                    right_str = f"({right_str})"
        
        return f"{left_str}{self._operator_symbol()}{right_str}"

    def _get_precedence(self, op_node: Expression) -> int:
        """Helper to determine operator precedence for __str__ formatting."""
        if isinstance(op_node, Power): return 3
        if isinstance(op_node, (Multiplication, Division)): return 2
        if isinstance(op_node, (Addition, Subtraction)): return 1
        return 0 # For Number, Variable, UnaryOperation

    def _is_left_associative(self, op_node: Expression) -> bool:
        """Helper to determine if an operator is left-associative."""
        # Power is right-associative, all others implemented here are left-associative
        return not isinstance(op_node, Power)


class Addition(BinaryOperation):
    """Represents the addition operation."""
    def _operator_symbol(self) -> str:
        return "+"

    def evaluate(self, assignment: dict) -> float:
        """Evaluates the sum of the left and right operands."""
        return self.left.evaluate(assignment) + self.right.evaluate(assignment)

    def differentiate(self, var_name: str):
        """Applies the sum rule: d/dx(u+v) = du/dx + dv/dx."""
        return Addition(self.left.differentiate(var_name), self.right.differentiate(var_name)).simplify()

    def simplify(self):
        """Simplifies the addition expression."""
        left_s = self.left.simplify()
        right_s = self.right.simplify()

        # Constant folding: 5 + 3 = 8
        if isinstance(left_s, Number) and isinstance(right_s, Number):
            return Number(left_s.value + right_s.value)
        
        # Identity: x + 0 = x
        if isinstance(left_s, Number) and left_s.value == 0:
            return right_s
        if isinstance(right_s, Number) and right_s.value == 0:
            return left_s
        
        # If no simplification, return a new Addition with simplified children
        return Addition(left_s, right_s)


class Subtraction(BinaryOperation):
    """Represents the subtraction operation."""
    def _operator_symbol(self) -> str:
        return "-"

    def evaluate(self, assignment: dict) -> float:
        """Evaluates the difference of the left and right operands."""
        return self.left.evaluate(assignment) - self.right.evaluate(assignment)

    def differentiate(self, var_name: str):
        """Applies the difference rule: d/dx(u-v) = du/dx - dv/dx."""
        return Subtraction(self.left.differentiate(var_name), self.right.differentiate(var_name)).simplify()

    def simplify(self):
        """Simplifies the subtraction expression."""
        left_s = self.left.simplify()
        right_s = self.right.simplify()

        # Constant folding: 5 - 3 = 2
        if isinstance(left_s, Number) and isinstance(right_s, Number):
            return Number(left_s.value - right_s.value)
        
        # Identity: x - 0 = x
        if isinstance(right_s, Number) and right_s.value == 0:
            return left_s
        
        # If no simplification, return a new Subtraction with simplified children
        return Subtraction(left_s, right_s)


class Multiplication(BinaryOperation):
    """Represents the multiplication operation."""
    def _operator_symbol(self) -> str:
        return "*"

    def evaluate(self, assignment: dict) -> float:
        """Evaluates the product of the left and right operands."""
        return self.left.evaluate(assignment) * self.right.evaluate(assignment)

    def differentiate(self, var_name: str):
        """Applies the product rule: d/dx(uv) = u'v + uv'."""
        u_prime_v = Multiplication(self.left.differentiate(var_name), self.right)
        u_v_prime = Multiplication(self.left, self.right.differentiate(var_name))
        return Addition(u_prime_v, u_v_prime).simplify()

    def simplify(self):
        """Simplifies the multiplication expression."""
        left_s = self.left.simplify()
        right_s = self.right.simplify()

        # Constant folding: 5 * 3 = 15
        if isinstance(left_s, Number) and isinstance(right_s, Number):
            return Number(left_s.value * right_s.value)
        
        # Zero property: x * 0 = 0
        if (isinstance(left_s, Number) and left_s.value == 0) or \
           (isinstance(right_s, Number) and right_s.value == 0):
            return Number(0)
        
        # Identity: x * 1 = x
        if isinstance(left_s, Number) and left_s.value == 1:
            return right_s
        if isinstance(right_s, Number) and right_s.value == 1:
            return left_s
        
        # If no simplification, return a new Multiplication with simplified children
        return Multiplication(left_s, right_s)


class Division(BinaryOperation):
    """Represents the division operation."""
    def _operator_symbol(self) -> str:
        return "/"

    def evaluate(self, assignment: dict) -> float:
        """Evaluates the division of the left by the right operand."""
        denominator = self.right.evaluate(assignment)
        if denominator == 0:
            raise ZeroDivisionError("Division by zero during evaluation.")
        return self.left.evaluate(assignment) / denominator

    def differentiate(self, var_name: str):
        """Applies the quotient rule: d/dx(u/v) = (u'v - uv') / v^2."""
        u_prime_v = Multiplication(self.left.differentiate(var_name), self.right)
        u_v_prime = Multiplication(self.left, self.right.differentiate(var_name))
        numerator = Subtraction(u_prime_v, u_v_prime)
        denominator_squared = Power(self.right, Number(2))
        return Division(numerator, denominator_squared).simplify()

    def simplify(self):
        """Simplifies the division expression."""
        left_s = self.left.simplify()
        right_s = self.right.simplify()

        # Constant folding: 6 / 3 = 2
        if isinstance(left_s, Number) and isinstance(right_s, Number):
            if right_s.value == 0:
                raise ZeroDivisionError("Division by zero during simplification.")
            return Number(left_s.value / right_s.value)
        
        # Identity: x / 1 = x
        if isinstance(right_s, Number) and right_s.value == 1:
            return left_s
        
        # Zero numerator: 0 / x = 0 (if x is not 0)
        if isinstance(left_s, Number) and left_s.value == 0:
            # We assume right_s is not 0 for simplification, evaluation will catch 0
            return Number(0)
        
        # If no simplification, return a new Division with simplified children
        return Division(left_s, right_s)


class Power(BinaryOperation):
    """Represents the exponentiation operation (base**exponent)."""
    def _operator_symbol(self) -> str:
        return "**"

    def evaluate(self, assignment: dict) -> float:
        """Evaluates base raised to the power of exponent."""
        base_val = self.left.evaluate(assignment)
        exp_val = self.right.evaluate(assignment)
        try:
            result = base_val ** exp_val
            # Explicitly check if the result is complex (has a non-zero imaginary part)
            # as Python's ** operator returns complex numbers for cases like (-2)**0.5
            if isinstance(result, complex) and result.imag != 0:
                raise ValueError("Result is a complex number, not supported for real-valued operations.")
            return float(result) # Ensure it's a float
        except ZeroDivisionError: # 0**-ve
            raise ZeroDivisionError("0 raised to a negative power is undefined.")
        except ValueError as e: # Catch other ValueErrors (e.g., from base/exp evaluation)
            raise ValueError(f"Cannot evaluate power for real numbers: {e}")


    def differentiate(self, var_name: str):
        """
        Symbolically differentiates the power expression.
        Supports:
        1. Power Rule: d/dx(u^n) = n * u^(n-1) * u' (where n is a constant number)
        2. Exponential Rule: d/dx(a^u) = a^u * ln(a) * u' (where a is a constant number)
        """
        # Case 1: Exponent is a constant (e.g., x^2, (sin(x))^3)
        if isinstance(self.right, Number):
            n = self.right.value
            
            # Special case for n=0: d/dx(u^0) = d/dx(1) = 0
            if n == 0:
                return Number(0).simplify()
            
            # Special case for n=1: d/dx(u^1) = d/dx(u) = u'
            if n == 1:
                return self.left.differentiate(var_name).simplify()
            
            # General power rule for n != 0, 1
            new_exponent = Number(n - 1)
            term1 = Multiplication(Number(n), Power(self.left, new_exponent))
            return Multiplication(term1, self.left.differentiate(var_name)).simplify()

        # Case 2: Base is a constant and exponent is a function of the variable (e.g., 3^x, 5^(sin(x)))
        if isinstance(self.left, Number) and not isinstance(self.right, Number):
            a = self.left.value
            
            if a <= 0: 
                if a == 0: # 0^u, derivative is 0 if u > 0. If u <= 0, it's undefined.
                    return Number(0).simplify() 
                raise ValueError("Differentiation of a^u for constant a <= 0 is complex for real functions and not fully supported.")
            
            ln_a = Number(math.log(a))
            u_prime = self.right.differentiate(var_name)
            
            # Result: a^u * ln(a) * u'
            return Multiplication(Multiplication(self, ln_a), u_prime).simplify()

        # Case 3: Both base and exponent are functions of the variable (f(x)^g(x))
        raise NotImplementedError(
            f"Symbolic differentiation for f(x)^g(x) where both f(x) and g(x) "
            f"are functions of '{var_name}' is not supported in this tool's scope. "
            f"Only constant exponents (Power Rule) or constant bases (Exponential Rule) are supported."
        )

    def simplify(self):
        """Simplifies the power expression."""
        left_s = self.left.simplify()
        right_s = self.right.simplify()

        # Constant folding: 2**3 = 8
        if isinstance(left_s, Number) and isinstance(right_s, Number):
            try:
                return Number(left_s.value ** right_s.value)
            except (ZeroDivisionError, ValueError):
                # Re-raise if it's an invalid power calculation
                raise
        
        # Identity: x**0 = 1 (for x != 0)
        if isinstance(right_s, Number) and right_s.value == 0:
            if isinstance(left_s, Number) and left_s.value == 0:
                # 0**0 is usually undefined or 1 depending on context. For simplicity, we'll keep it as 1.
                return Number(1) 
            return Number(1)
        
        # Identity: x**1 = x
        if isinstance(right_s, Number) and right_s.value == 1:
            return left_s
        
        # Identity: 0**x = 0 (for x > 0)
        if isinstance(left_s, Number) and left_s.value == 0:
            # Assuming x > 0. If x <= 0, it's undefined.
            return Number(0)
        
        # Identity: 1**x = 1
        if isinstance(left_s, Number) and left_s.value == 1:
            return Number(1)
        
        # If no simplification, return a new Power with simplified children
        return Power(left_s, right_s)


class UnaryOperation(Expression, ABC):
    """Abstract base class for unary operations (e.g., Sine, Cosine)."""
    def __init__(self, operand: Expression):
        if not isinstance(operand, Expression):
            raise TypeError("Operand of a unary operation must be an Expression object.")
        self.operand = operand

    @abstractmethod
    def _function_name(self) -> str:
        """Returns the string name of the function (e.g., 'sin', 'cos')."""
        pass

    def __str__(self) -> str:
        """Returns a string representation of the unary operation."""
        return f"{self._function_name()}({self.operand})"

    def simplify(self):
        """Simplifies the operand of the unary operation."""
        simplified_operand = self.operand.simplify()
        # If the operand simplified to a number, evaluate the function
        if isinstance(simplified_operand, Number):
            try:
                # Create a temporary instance of the current unary operation type
                # with the simplified number operand, then evaluate it.
                temp_op = type(self)(simplified_operand)
                return Number(temp_op.evaluate({}))
            except (ValueError, ZeroDivisionError):
                # If evaluation fails (e.g., ln(0)), return the simplified operand
                return type(self)(simplified_operand)
        return type(self)(simplified_operand) # Return new instance with simplified operand


class Sine(UnaryOperation):
    """Represents the sine function."""
    def _function_name(self) -> str:
        return "sin"

    def evaluate(self, assignment: dict) -> float:
        """Evaluates the sine of the operand."""
        return math.sin(self.operand.evaluate(assignment))

    def differentiate(self, var_name: str):
        """Applies the chain rule for sine: d/dx(sin(u)) = cos(u) * u'."""
        return Multiplication(Cosine(self.operand), self.operand.differentiate(var_name)).simplify()


class Cosine(UnaryOperation):
    """Represents the cosine function."""
    def _function_name(self) -> str:
        return "cos"

    def evaluate(self, assignment: dict) -> float:
        """Evaluates the cosine of the operand."""
        return math.cos(self.operand.evaluate(assignment))

    def differentiate(self, var_name: str):
        """Applies the chain rule for cosine: d/dx(cos(u)) = -sin(u) * u'."""
        return Multiplication(Number(-1), Multiplication(Sine(self.operand), self.operand.differentiate(var_name))).simplify()


class Tangent(UnaryOperation):
    """Represents the tangent function."""
    def _function_name(self) -> str:
        return "tan"

    def evaluate(self, assignment: dict) -> float:
        """Evaluates the tangent of the operand."""
        return math.tan(self.operand.evaluate(assignment))

    def differentiate(self, var_name: str):
        """Applies the chain rule for tangent: d/dx(tan(u)) = sec^2(u) * u'."""
        # d/dx(tan(u)) = sec^2(u) * u' = (1/cos(u))^2 * u'
        sec_squared_u = Division(Number(1), Power(Cosine(self.operand), Number(2)))
        return Multiplication(sec_squared_u, self.operand.differentiate(var_name)).simplify()


class Exponential(UnaryOperation):
    """Represents the natural exponential function (e^x)."""
    def _function_name(self) -> str:
        return "exp" # or 'e' as a function

    def evaluate(self, assignment: dict) -> float:
        """Evaluates e raised to the power of the operand."""
        return math.exp(self.operand.evaluate(assignment))

    def differentiate(self, var_name: str):
        """Applies the chain rule for exponential: d/dx(e^u) = e^u * u'."""
        return Multiplication(self, self.operand.differentiate(var_name)).simplify()


class Logarithm(UnaryOperation):
    """Represents the natural logarithm function (ln(x))."""
    def _function_name(self) -> str:
        return "ln" # or 'log' for natural log

    def evaluate(self, assignment: dict) -> float:
        """Evaluates the natural logarithm of the operand."""
        operand_val = self.operand.evaluate(assignment)
        if operand_val <= 0:
            raise ValueError("Logarithm of non-positive number is undefined for real numbers.")
        return math.log(operand_val)

    def differentiate(self, var_name: str):
        """Applies the chain rule for logarithm: d/dx(ln(u)) = (1/u) * u'."""
        return Multiplication(Division(Number(1), self.operand), self.operand.differentiate(var_name)).simplify()
