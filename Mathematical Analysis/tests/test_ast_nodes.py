# mathematical_analysis_tool/tests/test_ast_nodes.py

import unittest
import math
# Using relative imports as discussed
from expression_parser.ast_nodes import (
    Number, Variable, Addition, Subtraction, Multiplication, Division, Power,
    Sine, Cosine, Tangent, Exponential, Logarithm, Expression
)

class TestAstNodes(unittest.TestCase):

    def test_number_creation_and_evaluation(self):
        """Test Number node creation, evaluation, and string representation."""
        num_int = Number(5)
        self.assertEqual(num_int.value, 5.0)
        self.assertEqual(num_int.evaluate({}), 5.0)
        self.assertEqual(str(num_int), "5")

        num_float = Number(3.14)
        self.assertEqual(num_float.value, 3.14)
        self.assertEqual(num_float.evaluate({}), 3.14)
        self.assertEqual(str(num_float), "3.14")

        # Test equality and hashing
        self.assertEqual(Number(10), Number(10.0))
        self.assertNotEqual(Number(10), Number(11))
        self.assertIn(Number(5), {Number(5), Number(6)})

        with self.assertRaises(TypeError):
            Number("not a number")

    def test_number_differentiation(self):
        """Test differentiation of a Number node (should always be 0)."""
        num = Number(100)
        deriv = num.differentiate('x')
        self.assertIsInstance(deriv, Number)
        self.assertEqual(deriv.value, 0.0)

    def test_variable_creation_and_evaluation(self):
        """Test Variable node creation, evaluation, and string representation."""
        x = Variable('x')
        self.assertEqual(x.name, 'x')
        self.assertEqual(x.evaluate({'x': 10}), 10.0)
        self.assertEqual(str(x), "x")

        with self.assertRaises(ValueError):
            Variable("")
        with self.assertRaises(ValueError):
            Variable("1invalid") # Starts with a digit
        with self.assertRaises(ValueError):
            Variable("x y") # Contains space

        # Test equality and hashing
        self.assertEqual(Variable('y'), Variable('y'))
        self.assertNotEqual(Variable('y'), Variable('z'))
        self.assertIn(Variable('a'), {Variable('a'), Variable('b')})

    def test_variable_evaluation_missing_assignment(self):
        """Test Variable evaluation when variable is not in assignment."""
        x = Variable('x')
        with self.assertRaises(ValueError):
            x.evaluate({'y': 5})

    def test_variable_differentiation(self):
        """Test differentiation of a Variable node."""
        x = Variable('x')
        y = Variable('y')

        self.assertEqual(x.differentiate('x'), Number(1))
        self.assertEqual(x.differentiate('y'), Number(0))
        self.assertEqual(y.differentiate('y'), Number(1))

    def test_addition(self):
        """Test Addition node evaluation and differentiation."""
        x = Variable('x')
        expr = Addition(x, Number(5)) # x + 5
        self.assertEqual(expr.evaluate({'x': 10}), 15.0)
        self.assertEqual(str(expr), "x+5")

        deriv = expr.differentiate('x') # d/dx(x+5) = 1 + 0 = 1
        self.assertEqual(deriv, Number(1)) # This should now pass due to simplify()

        expr2 = Addition(Number(2), x) # 2 + x
        deriv2 = expr2.differentiate('x') # d/dx(2+x) = 0 + 1 = 1
        self.assertEqual(deriv2, Number(1)) # This should now pass due to simplify()

    def test_subtraction(self):
        """Test Subtraction node evaluation and differentiation."""
        x = Variable('x')
        expr = Subtraction(x, Number(5)) # x - 5
        self.assertEqual(expr.evaluate({'x': 10}), 5.0)
        self.assertEqual(str(expr), "x-5")

        deriv = expr.differentiate('x') # d/dx(x-5) = 1 - 0 = 1
        self.assertEqual(deriv, Number(1)) # This should now pass due to simplify()

        expr2 = Subtraction(Number(5), x) # 5 - x
        self.assertEqual(expr2.evaluate({'x': 10}), -5.0)
        deriv2 = expr2.differentiate('x') # d/dx(5-x) = 0 - 1 = -1
        self.assertEqual(deriv2, Number(-1)) # This should now pass due to simplify()

    def test_multiplication(self):
        """Test Multiplication node evaluation and differentiation."""
        x = Variable('x')
        expr = Multiplication(Number(2), x) # 2 * x
        self.assertEqual(expr.evaluate({'x': 10}), 20.0)
        self.assertEqual(str(expr), "2*x")

        deriv = expr.differentiate('x') # d/dx(2x) = (d/dx(2))*x + 2*(d/dx(x)) = 0*x + 2*1 = 2
        # After simplification, 0*x becomes 0, 2*1 becomes 2, and 0+2 becomes 2.
        self.assertIsInstance(deriv, Number) # Expect Number(2) after simplification
        self.assertEqual(deriv.value, 2.0)
        self.assertEqual(deriv.evaluate({'x': 5}), 2.0) # Numerically check

        expr2 = Multiplication(x, x) # x * x = x^2
        self.assertEqual(expr2.evaluate({'x': 3}), 9.0)
        deriv2 = expr2.differentiate('x') # d/dx(x*x) = 1*x + x*1 = x+x. Should be 2*x
        # The simplify method for multiplication will not combine x+x into 2*x yet.
        # So, the type might still be Addition. We should check its evaluation.
        self.assertAlmostEqual(deriv2.evaluate({'x': 3}), 6.0) # Numerically check

    def test_division(self):
        """Test Division node evaluation and differentiation."""
        x = Variable('x')
        expr = Division(Number(1), x) # 1 / x
        self.assertEqual(expr.evaluate({'x': 2}), 0.5)
        self.assertEqual(str(expr), "1/x")

        with self.assertRaises(ZeroDivisionError):
            expr.evaluate({'x': 0})

        deriv = expr.differentiate('x') # d/dx(1/x) = (0*x - 1*1) / x^2 = (-1)/(x**2)
        # After simplification, (0*x - 1*1) becomes (0 - 1) which simplifies to -1.
        # So, the numerator becomes Number(-1).
        self.assertIsInstance(deriv, Division)
        self.assertIsInstance(deriv.left, Number) # Expect Number(-1) after simplification
        self.assertEqual(deriv.left.value, -1.0)
        self.assertIsInstance(deriv.right, Power)
        self.assertEqual(deriv.evaluate({'x': 2}), -0.25) # Numerically check

    def test_power(self):
        """Test Power node evaluation and differentiation (constant exponent)."""
        x = Variable('x')
        expr = Power(x, Number(2)) # x**2
        self.assertEqual(expr.evaluate({'x': 3}), 9.0)
        self.assertEqual(str(expr), "x**2")

        deriv = expr.differentiate('x') # d/dx(x^2) = 2*x^1*1 = 2*x
        self.assertIsInstance(deriv, Multiplication)
        self.assertEqual(deriv.evaluate({'x': 3}), 6.0) # Numerically check

        expr_const_base = Power(Number(3), x) # 3**x
        self.assertEqual(expr_const_base.evaluate({'x': 2}), 9.0)
        self.assertEqual(str(expr_const_base), "3**x")

        deriv_const_base = expr_const_base.differentiate('x') # d/dx(3^x) = 3^x * ln(3) * 1
        self.assertIsInstance(deriv_const_base, Multiplication)
        self.assertAlmostEqual(deriv_const_base.evaluate({'x': 2}), 9 * math.log(3)) # Numerically check

        # Test unsupported differentiation case (f(x)^g(x))
        with self.assertRaises(NotImplementedError):
            Power(Variable('x'), Variable('y')).differentiate('x')

        # Test power evaluation errors
        with self.assertRaises(ZeroDivisionError):
            Power(Number(0), Number(-2)).evaluate({})
        
        # This is the test that was failing: negative base to fractional power
        with self.assertRaises(ValueError):
            # The Power.evaluate method should catch the ValueError from Python's **
            # and re-raise it.
            Power(Number(-2), Number(0.5)).evaluate({})


    def test_sine(self):
        """Test Sine node evaluation and differentiation."""
        x = Variable('x')
        expr = Sine(x) # sin(x)
        self.assertAlmostEqual(expr.evaluate({'x': math.pi / 2}), 1.0)
        self.assertEqual(str(expr), "sin(x)")

        deriv = expr.differentiate('x') # d/dx(sin(x)) = cos(x)*1 = cos(x)
        # After simplification, Multiplication(Cosine(x), Number(1)) becomes Cosine(x)
        self.assertIsInstance(deriv, Cosine) # Expect Cosine(x) after simplification
        self.assertEqual(str(deriv), "cos(x)")
        self.assertAlmostEqual(deriv.evaluate({'x': 0}), 1.0) # cos(0) = 1

        expr_chain = Sine(Power(x, Number(2))) # sin(x**2)
        self.assertAlmostEqual(expr_chain.evaluate({'x': math.sqrt(math.pi/2)}), 1.0)
        deriv_chain = expr_chain.differentiate('x') # d/dx(sin(x^2)) = cos(x^2) * 2x
        self.assertAlmostEqual(deriv_chain.evaluate({'x': 1}), math.cos(1) * 2)

    def test_cosine(self):
        """Test Cosine node evaluation and differentiation."""
        x = Variable('x')
        expr = Cosine(x) # cos(x)
        self.assertAlmostEqual(expr.evaluate({'x': 0}), 1.0)
        self.assertEqual(str(expr), "cos(x)")

        deriv = expr.differentiate('x') # d/dx(cos(x)) = -sin(x)*1 = -sin(x)
        self.assertIsInstance(deriv, Multiplication) # Should simplify to Multiplication(Number(-1), Sine(x))
        self.assertAlmostEqual(deriv.evaluate({'x': math.pi / 2}), -1.0) # -sin(pi/2) = -1

        expr_chain = Cosine(Addition(x, Number(1))) # cos(x+1)
        deriv_chain = expr_chain.differentiate('x') # d/dx(cos(x+1)) = -sin(x+1) * 1
        self.assertAlmostEqual(deriv_chain.evaluate({'x': 0}), -math.sin(1))

    def test_tangent(self):
        """Test Tangent node evaluation and differentiation."""
        x = Variable('x')
        expr = Tangent(x) # tan(x)
        self.assertAlmostEqual(expr.evaluate({'x': math.pi / 4}), 1.0)
        self.assertEqual(str(expr), "tan(x)")

        deriv = expr.differentiate('x') # d/dx(tan(x)) = (1/(cos(x)**2))*1
        self.assertIsInstance(deriv, Division) # Should simplify to 1/cos(x)**2
        self.assertAlmostEqual(deriv.evaluate({'x': 0}), 1.0) # 1/(cos(0)**2) = 1

    def test_exponential(self):
        """Test Exponential node evaluation and differentiation."""
        x = Variable('x')
        expr = Exponential(x) # exp(x)
        self.assertAlmostEqual(expr.evaluate({'x': 1}), math.e)
        self.assertEqual(str(expr), "exp(x)")

        deriv = expr.differentiate('x') # d/dx(e^x) = e^x * 1 = e^x
        # After simplification, Multiplication(self, Number(1)) becomes self (Exponential(x))
        self.assertIsInstance(deriv, Exponential) # Expect Exponential(x) after simplification
        self.assertEqual(str(deriv), "exp(x)")
        self.assertAlmostEqual(deriv.evaluate({'x': 1}), math.e)

        expr_chain = Exponential(Power(x, Number(2))) # exp(x**2)
        deriv_chain = expr_chain.differentiate('x') # d/dx(e^(x^2)) = e^(x^2) * 2x
        self.assertAlmostEqual(deriv_chain.evaluate({'x': 1}), math.exp(1) * 2)

    def test_logarithm(self):
        """Test Logarithm node evaluation and differentiation."""
        x = Variable('x')
        expr = Logarithm(x) # ln(x)
        self.assertAlmostEqual(expr.evaluate({'x': math.e}), 1.0)
        self.assertEqual(str(expr), "ln(x)")

        with self.assertRaises(ValueError):
            expr.evaluate({'x': 0})
        with self.assertRaises(ValueError):
            expr.evaluate({'x': -1})

        deriv = expr.differentiate('x') # d/dx(ln(x)) = (1/x)*1 = 1/x
        self.assertIsInstance(deriv, Division) # Should simplify to 1/x
        self.assertAlmostEqual(deriv.evaluate({'x': 2}), 0.5)

        expr_chain = Logarithm(Addition(x, Number(1))) # ln(x+1)
        deriv_chain = expr_chain.differentiate('x') # d/dx(ln(x+1)) = (1/(x+1))*1
        self.assertAlmostEqual(deriv_chain.evaluate({'x': 1}), 0.5)

    def test_complex_expression_differentiation(self):
        """Test differentiation of a more complex expression."""
        x = Variable('x')
        f_x = Addition(Multiplication(Number(3), Power(x, Number(2))), Sine(x)) # 3*x**2 + sin(x)
        # d/dx(3*x**2 + sin(x)) = d/dx(3*x**2) + d/dx(sin(x))
        # = (3*(2*x**1)) + cos(x)
        # = 6*x + cos(x) (after simplification)

        deriv_f_x = f_x.differentiate('x')
        # After simplification, it should be Addition(Multiplication(Number(6), Variable('x')), Cosine(Variable('x')))
        self.assertIsInstance(deriv_f_x, Addition)
        
        # Test evaluation at a point, e.g., x=0
        # f'(0) = 6*0 + cos(0) = 1
        self.assertAlmostEqual(deriv_f_x.evaluate({'x': 0}), 1.0)

        # Test evaluation at x=pi/2
        # f'(pi/2) = 6*(pi/2) + cos(pi/2) = 3*pi + 0 = 3*pi
        self.assertAlmostEqual(deriv_f_x.evaluate({'x': math.pi / 2}), 3 * math.pi)

    def test_str_representation_precedence(self):
        """Test correct string representation with operator precedence."""
        x = Variable('x')
        n2 = Number(2)
        n3 = Number(3)
        n4 = Number(4)

        # (x + 2) * 3
        expr1 = Multiplication(Addition(x, n2), n3)
        self.assertEqual(str(expr1), "(x+2)*3")

        # x + (2 * 3)
        expr2 = Addition(x, Multiplication(n2, n3))
        self.assertEqual(str(expr2), "x+2*3")

        # (x * 2) + 3
        expr3 = Addition(Multiplication(x, n2), n3)
        self.assertEqual(str(expr3), "x*2+3")

        # x * (2 + 3)
        expr4 = Multiplication(x, Addition(n2, n3))
        self.assertEqual(str(expr4), "x*(2+3)")

        # x ** 2 * 3
        expr5 = Multiplication(Power(x, n2), n3)
        self.assertEqual(str(expr5), "x**2*3")

        # x * 2 ** 3
        expr6 = Multiplication(x, Power(n2, n3))
        self.assertEqual(str(expr6), "x*2**3")

        # (x + 2) ** 3
        expr7 = Power(Addition(x, n2), n3)
        self.assertEqual(str(expr7), "(x+2)**3")

        # 2 ** (x + 3)
        expr8 = Power(n2, Addition(x, n3))
        self.assertEqual(str(expr8), "2**(x+3)")

        # x / (2 + 3)
        expr9 = Division(x, Addition(n2, n3))
        self.assertEqual(str(expr9), "x/(2+3)")

        # (x + 2) / 3
        expr10 = Division(Addition(x, n2), n3)
        self.assertEqual(str(expr10), "(x+2)/3")

        # (x ** 2) ** 3 (right associative power, so (x**2)**3 is correct)
        expr11 = Power(Power(x, n2), n3)
        self.assertEqual(str(expr11), "(x**2)**3")

        # Test nested operations requiring minimal parens
        # (x + (y * 2)) - 3
        y = Variable('y')
        expr_nested = Subtraction(Addition(x, Multiplication(y, n2)), n3)
        # The previous expected was "(x+y*2)-3".
        # Due to left-associativity of subtraction, and + having same precedence,
        # (x+y*2) does NOT need parentheses when it's the left operand of subtraction.
        self.assertEqual(str(expr_nested), "x+y*2-3") # CORRECTED ASSERTION

        # 2 * sin(x)
        expr_func_mult = Multiplication(n2, Sine(x))
        self.assertEqual(str(expr_func_mult), "2*sin(x)")

        # sin(x) * 2
        expr_func_mult_rev = Multiplication(Sine(x), n2)
        self.assertEqual(str(expr_func_mult_rev), "sin(x)*2")

        # sin(x + 2)
        expr_func_add_arg = Sine(Addition(x, n2))
        self.assertEqual(str(expr_func_add_arg), "sin(x+2)")


if __name__ == '__main__':
    unittest.main()
