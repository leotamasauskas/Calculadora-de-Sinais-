import sympy as sp
import numpy as np
import re

class SignalCore:
    def __init__(self, expr_str, var_name='t', is_discrete=False):
        self.var_name = var_name
        self.is_discrete = is_discrete
        self.var = sp.Symbol(self.var_name)
        self.expr_str = expr_str
        self.expr = self._parse_expression(expr_str)
        # Create a fast numerical evaluator
        self._lambdify_func = sp.lambdify(self.var, self.expr, modules=['numpy', 'scipy'])

    def _parse_expression(self, expr_str):
        if not expr_str:
            return sp.Integer(0)
            
        # Replace common portuguese math notations and 'e'
        expr_str = expr_str.replace('sen', 'sin')
        expr_str = expr_str.replace('tg', 'tan')
        # Replace 'e' with SymPy's E only when it's a standalone variable or followed by ^
        expr_str = re.sub(r'\be\b', 'E', expr_str)
        
        # Convert ^ to ** for python compatibility
        expr_str = expr_str.replace('^', '**')
        
        try:
            # We allow implicit multiplication with transformations
            from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
            transformations = standard_transformations + (implicit_multiplication_application,)
            
            expr = parse_expr(expr_str, transformations=transformations)
            return expr
        except Exception as e:
            raise ValueError(f"Erro ao interpretar a expressão '{expr_str}': {str(e)}")

    def evaluate(self, time_array):
        """Evaluate the signal over a numerical array"""
        try:
            # lambdify returns a scalar if time_array is not a full array-like in some edge cases
            # so we ensure the output is an array of the same shape
            result = self._lambdify_func(time_array)
            if np.isscalar(result):
                return np.full_like(time_array, result, dtype=float)
            return result
        except Exception as e:
            # Fallback if evaluation fails (e.g. division by zero might yield inf)
            return np.zeros_like(time_array)

    def is_even(self):
        """Check if f(t) == f(-t)"""
        f_neg_t = self.expr.subs(self.var, -self.var)
        # Simplify the difference to check equality
        diff = sp.simplify(self.expr - f_neg_t)
        return diff == 0

    def is_odd(self):
        """Check if f(t) == -f(-t)"""
        f_neg_t = self.expr.subs(self.var, -self.var)
        diff = sp.simplify(self.expr + f_neg_t)
        return diff == 0

    def energy(self, t_start=-sp.oo, t_end=sp.oo):
        """
        Calculate continuous or discrete energy.
        For continuous: Integral(|x(t)|^2 dt)
        For discrete: Sum(|x[n]|^2)
        """
        magnitude_sq = sp.Abs(self.expr)**2
        try:
            if self.is_discrete:
                e = sp.Sum(magnitude_sq, (self.var, t_start, t_end)).doit()
            else:
                e = sp.integrate(magnitude_sq, (self.var, t_start, t_end))
            return sp.N(e)
        except Exception:
            return None # Could not compute

    def power(self, T=None):
        """
        Calculate average power.
        """
        magnitude_sq = sp.Abs(self.expr)**2
        try:
            if self.is_discrete:
                if T is None:
                    # Limit N->oo 1/(2N+1) Sum(|x[n]|^2, -N, N)
                    N = sp.Symbol('N', integer=True, positive=True)
                    s = sp.Sum(magnitude_sq, (self.var, -N, N)).doit()
                    p = sp.limit(s / (2*N + 1), N, sp.oo)
                else:
                    # Period T (in samples T is an integer)
                    p = sp.Sum(magnitude_sq, (self.var, 0, T-1)).doit() / T
            else:
                if T is None:
                    # Limit T->oo 1/(2T) Integral(|x(t)|^2, -T, T)
                    T_sym = sp.Symbol('T_lim', positive=True)
                    integral = sp.integrate(magnitude_sq, (self.var, -T_sym, T_sym))
                    p = sp.limit(integral / (2*T_sym), T_sym, sp.oo)
                else:
                    p = sp.integrate(magnitude_sq, (self.var, 0, T)) / T
            return sp.N(p)
        except Exception:
            return None

    def shift(self, t0):
        """x(t - t0)"""
        new_expr = self.expr.subs(self.var, self.var - t0)
        return SignalCore(str(new_expr), self.var_name, self.is_discrete)

    def reflect(self):
        """x(-t)"""
        new_expr = self.expr.subs(self.var, -self.var)
        return SignalCore(str(new_expr), self.var_name, self.is_discrete)
        
    def __add__(self, other):
        if isinstance(other, SignalCore):
            new_expr = self.expr + other.expr
        else:
            new_expr = self.expr + other
        return SignalCore(str(new_expr), self.var_name, self.is_discrete)
        
    def __mul__(self, other):
        if isinstance(other, SignalCore):
            new_expr = self.expr * other.expr
        else:
            new_expr = self.expr * other
        return SignalCore(str(new_expr), self.var_name, self.is_discrete)
        
    def __truediv__(self, other):
        if isinstance(other, SignalCore):
            new_expr = self.expr / other.expr
        else:
            new_expr = self.expr / other
        return SignalCore(str(new_expr), self.var_name, self.is_discrete)

    def get_latex(self):
        return sp.latex(self.expr)
