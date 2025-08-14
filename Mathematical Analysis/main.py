# MATHEMATICAL_ANALYSIS_TOOL/main.py

import sys
import re

# Using absolute imports from the top-level package
from symbolic_analyzer.analyzer import SymbolicAnalyzer
from utils.custom_exceptions import (
    MathematicalAnalysisError, InvalidInputError, ParsingError,
    EvaluationError, DifferentiationError, PlottingError
)
from.reporting import Reporter

def run_cli():
    """
    Runs the command-line interface for the Mathematical Analysis Tool.
    Allows users to evaluate and differentiate expressions.
    """
    analyzer = SymbolicAnalyzer()
    reporter = Reporter()
    print("Welcome to the Mathematical Analysis Tool!")
    print("Type 'help' for commands, or 'exit' to quit.")

    while True:
        try:
            full_command = input("\n>>> ").strip()
            command_lower = full_command.lower()

            if command_lower == 'exit':
                print("Exiting the tool. Goodbye!")
                break
            elif command_lower == 'help':
                print("\nAvailable commands:")
                print("  eval <expression> [var1=val1, var2=val2, ...]")
                print("    - Evaluates the given expression. Provide variable assignments as comma-separated key=value pairs.")
                print("    - Example: eval x + 2*y x=10,y=5")
                print("    - Example: eval sin(pi/2) pi=3.14159")
                print("  diff <expression> <variable>")
                print("    - Differentiates the expression with respect to the specified variable.")
                print("    - Example: diff x**2 + 3*x x")
                print("  plot <expression> <variable> <x_min> <x_max> [num_points]")
                print("    - Plots the given expression over a range. (Placeholder functionality)")
                print("  help")
                print("    - Displays this help message.")
                print("  exit")
                print("    - Quits the application.")
            elif command_lower.startswith('eval '):
                content = full_command[len('eval '):].strip()
                
                expression_str = ""
                assignments_str = ""

                # Find the first occurrence of a variable assignment pattern (e.g., 'x=')
                assignment_start_index = -1
                match = re.search(r'\b[a-zA-Z_][a-zA-Z0-9_]*\s*=', content)
                if match:
                    assignment_start_index = match.start()

                if assignment_start_index != -1:
                    expression_str = content[:assignment_start_index].strip()
                    assignments_str = content[assignment_start_index:].strip()
                else:
                    expression_str = content
                
                if not expression_str:
                    raise InvalidInputError("Evaluation command requires an expression.")

                assignments = {}
                if assignments_str:
                    for assignment_pair in assignments_str.split(','):
                        if '=' not in assignment_pair:
                            raise InvalidInputError(f"Invalid assignment format: '{assignment_pair}'. Expected 'var=val'.")
                        var, val_str = assignment_pair.split('=', 1)
                        assignments[var.strip()] = val_str.strip()

                result = analyzer.evaluate_expression(expression_str, assignments)
                print(reporter.format_result(result))

            elif command_lower.startswith('diff '):
                content = full_command[len('diff '):].strip()
                parts = content.split(' ', 1)

                if len(parts) != 2:
                    raise InvalidInputError("Invalid 'diff' command format. Expected 'diff <expression> <variable>'.")
                
                expression_str = parts[0]
                var_name = parts[1]

                derivative_ast = analyzer.differentiate_expression(expression_str, var_name)
                print(f"Derivative: {reporter.format_expression(derivative_ast)}")

            elif command_lower.startswith('plot '):
                parts = full_command[len('plot '):].strip().split(' ')
                if len(parts) < 4:
                    raise InvalidInputError("Invalid 'plot' command format. Expected 'plot <expression> <variable> <x_min> <x_max> [num_points]'.")
                
                expression_str = parts[0]
                var_name = parts[1]
                
                try:
                    x_min = float(parts[2])
                    x_max = float(parts[3])
                    num_points = int(parts[4]) if len(parts) > 4 else 100
                except ValueError:
                    raise InvalidInputError("Invalid number format for plot range or points.")

                reporter.plot_function(expression_str, var_name, x_min, x_max, num_points)

            else:
                print("Unknown command. Type 'help' for a list of commands.")

        except (MathematicalAnalysisError) as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}. Please try again or report this issue.")

if __name__ == "__main__":
    run_cli()
