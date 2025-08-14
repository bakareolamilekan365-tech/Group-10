# MATHEMATICAL_ANALYSIS_TOOL/utils/validation.py

import math
# Using absolute imports from the top-level package
from utils.custom_exceptions import InvalidInputError

# Define reserved names that cannot be used as variables
RESERVED_NAMES = {"sin", "cos", "tan", "exp", "ln"} 

def validate_float(value_str: str, param_name: str = "Input") -> float:
    """
    Validates if a string can be converted to a float.
    Args:
        value_str (str): The string value to validate.
        param_name (str): The name of the parameter being validated (for error messages).
    Returns:
        float: The converted float value.
    Raises:
        InvalidInputError: If the string cannot be converted to a float.
    """
    try:
        return float(value_str)
    except ValueError:
        raise InvalidInputError(f"{param_name} must be a valid number. Received: '{value_str}'.")

def validate_integer(value_str: str, param_name: str = "Input") -> int:
    """
    Validates if a string can be converted to an integer.
    Args:
        value_str (str): The string value to validate.
        param_name (str): The name of the parameter being validated (for error messages).
    Returns:
        int: The converted integer value.
    Raises:
        InvalidInputError: If the string cannot be converted to an integer.
    """
    try:
        return int(value_str)
    except ValueError:
        try:
            float_val = float(value_str)
            if not float_val.is_integer():
                raise ValueError
            if '.' in value_str and 'e' not in value_str.lower():
                raise ValueError
            return int(float_val)
        except ValueError:
            raise InvalidInputError(f"{param_name} must be a valid integer. Received: '{value_str}'.")

def validate_positive_number(value: float, param_name: str = "Value") -> float:
    """
    Validates if a number is strictly positive (> 0).
    Args:
        value (float): The number to validate.
        param_name (str): The name of the parameter being validated.
    Returns:
        float: The validated number.
    Raises:
        InvalidInputError: If the number is not positive.
    """
    if value <= 0:
        raise InvalidInputError(f"{param_name} must be a positive number (> 0). Received: {value}.")
    return value

def validate_non_negative_number(value: float, param_name: str = "Value") -> float:
    """
    Validates if a number is non-negative (>= 0).
    Args:
        value (float): The number to validate.
        param_name (str): The name of the parameter being validated.
    Returns:
        float: The validated number.
    Raises:
        InvalidInputError: If the number is negative.
    """
    if value < 0:
        raise InvalidInputError(f"{param_name} must be a non-negative number (>= 0). Received: {value}.")
    return value

def validate_range(value: float, min_val: float = -math.inf, max_val: float = math.inf, param_name: str = "Value") -> float:
    """
    Validates if a number falls within a specified range [min_val, max_val].
    Args:
        value (float): The number to validate.
        min_val (float): The minimum allowed value (inclusive).
        max_val (float): The maximum allowed value (inclusive).
        param_name (str): The name of the parameter being validated.
    Returns:
        float: The validated number.
    Raises:
        InvalidInputError: If the number is outside the range.
    """
    if not (min_val <= value <= max_val):
        raise InvalidInputError(f"{param_name} must be between {min_val} and {max_val} (inclusive). Received: {value}.")
    return value

def validate_variable_name(name: str) -> str:
    """
    Validates if a string is a valid variable name, not conflicting with reserved keywords/functions.
    Args:
        name (str): The string to validate as a variable name.
    Returns:
        str: The validated variable name.
    Raises:
        InvalidInputError: If the name is not a valid identifier or is a reserved name.
    """
    if not isinstance(name, str) or not name.strip():
        raise InvalidInputError("Variable name cannot be empty.")
    if not name.isidentifier():
        raise InvalidInputError(f"'{name}' is not a valid variable name. Must start with a letter or underscore, followed by letters, numbers, or underscores.")
    
    if name.lower() in RESERVED_NAMES:
        raise InvalidInputError(f"'{name}' is a reserved keyword or function name and cannot be used as a variable.")
    
    return name
