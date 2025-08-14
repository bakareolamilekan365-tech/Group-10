# MATHEMATICAL_ANALYSIS_TOOL/reporting.py

# Corrected imports to use absolute paths from the package root, as this file is in the root
from expression_parser.ast_nodes import Expression, Number, Variable
from utils.custom_exceptions import PlottingError, EvaluationError, ParsingError
from symbolic_analyzer.analyzer import SymbolicAnalyzer # For plotting evaluation

class Reporter:
    """
    Handles formatting and reporting of mathematical analysis results.
    Can be extended for advanced features like plotting.
    """

    def __init__(self):
        self.analyzer = SymbolicAnalyzer() # Initialize analyzer for plotting evaluation

    def format_expression(self, expr: Expression) -> str:
        """
        Returns a user-friendly string representation of an AST expression.
        Args:
            expr (Expression): The AST node to format.
        Returns:
            str: A string representation of the expression.
        """
        if not isinstance(expr, Expression):
            raise TypeError("Input must be an Expression object.")
        return str(expr)

    def format_result(self, result) -> str:
        """
        Formats a numerical result for display.
        Args:
            result: The numerical result (float, int).
        Returns:
            str: A formatted string.
        """
        if isinstance(result, (int, float)):
            # Format floats to a reasonable precision, avoid .0 for integers
            if result == int(result):
                return f"Result: {int(result)}"
            return f"Result: {result:.7f}".rstrip('0').rstrip('.') # Limit precision, remove trailing zeros
        return f"Output: {result}" # For non-numeric results if any are introduced later

    def plot_function(self, func_expr_str: str, var_name: str, x_min: float, x_max: float, num_points: int = 100):
        """
        (Placeholder for future plotting functionality)
        This method would typically generate a plot of the function.
        For a command-line tool, this might involve generating data points
        that could be fed to an external plotting library or saved to a file.
        """
        print(f"\n--- Plotting Function ---")
        print(f"Function: {func_expr_str}")
        print(f"Variable: {var_name}")
        print(f"Range: [{x_min}, {x_max}] with {num_points} points")
        print("Plotting functionality is not yet fully implemented for direct graphical output in this CLI.")
        print("You can manually evaluate points to plot them.")
        
        # Example of how data points could be generated for external plotting
        # This part is just for demonstration and doesn't produce a plot directly.
        points = []
        if num_points > 1:
            step = (x_max - x_min) / (num_points - 1)
        else:
            step = 0 # Handle single point case

        print("\nGenerated data points (x, y):")
        for i in range(num_points):
            x_val = x_min + i * step
            try:
                y_val = self.analyzer.evaluate_expression(func_expr_str, {var_name: x_val})
                points.append((x_val, y_val))
                print(f"({x_val:.4f}, {y_val:.4f})")
            except (EvaluationError, ParsingError) as e:
                print(f"({x_val:.4f}, NaN) - Error: {e}")
                points.append((x_val, float('nan'))) # Mark as Not a Number

        raise PlottingError("Plotting functionality is a placeholder and not fully implemented for direct graphical output.")

