import math
import sympy as sp

def get_function(expr_str):
    """Parses a string into a lambda function using SymPy."""
    x = sp.symbols('x')
    try:
        # Sympify converts string to sympy expression
        expr = sp.sympify(expr_str)
        f = sp.lambdify(x, expr, modules=['math', 'sympy'])
        return f, expr, x
    except Exception as e:
        return None, None, None

def get_derivative(expr, x_symbol):
    """Calculates derivative of the expression."""
    diff_expr = sp.diff(expr, x_symbol)
    return sp.lambdify(x_symbol, diff_expr, modules=['math', 'sympy'])

# ==========================================
# NUMERICAL METHODS
# ==========================================

def bisection_method(func, a, b, tol, max_iter):
    steps = []
    if func(a) * func(b) >= 0:
        return None, "Initial guesses do not bracket the root (f(a)*f(b) >= 0).", steps
    
    c_old = a
    for i in range(1, max_iter + 1):
        c = (a + b) / 2
        f_c = func(c)
        error = abs(c - c_old) if i > 1 else abs(b - a)
        
        steps.append({
            "iter": i, "a": a, "b": b, "root": c, "f_root": f_c, "error": error
        })
        
        if abs(f_c) < tol or error < tol:
            return c, "Converged", steps
            
        if func(a) * f_c < 0:
            b = c
        else:
            a = c
        c_old = c
            
    return c, "Max iterations reached", steps

def regula_falsi(func, a, b, tol, max_iter):
    steps = []
    if func(a) * func(b) >= 0:
        return None, "Initial guesses do not bracket the root.", steps
        
    c_old = a
    for i in range(1, max_iter + 1):
        fa = func(a)
        fb = func(b)
        if (fb - fa) == 0:
            return None, "Division by zero error", steps
            
        c = (a * fb - b * fa) / (fb - fa)
        f_c = func(c)
        error = abs(c - c_old) if i > 1 else abs(b - a)
        
        steps.append({
            "iter": i, "a": a, "b": b, "root": c, "f_root": f_c, "error": error
        })
        
        if abs(f_c) < tol or error < tol:
            return c, "Converged", steps
            
        if func(a) * f_c < 0:
            b = c
        else:
            a = c
        c_old = c
            
    return c, "Max iterations reached", steps

def newton_raphson(func_str, x0, tol, max_iter):
    # Re-parse to get sympy object for derivative
    f, expr, x_sym = get_function(func_str)
    f_prime = get_derivative(expr, x_sym)
    steps = []
    
    xr = x0
    for i in range(1, max_iter + 1):
        fx = f(xr)
        fpx = f_prime(xr)
        
        if fpx == 0:
            return None, "Derivative is zero. Method fails.", steps
            
        xr_new = xr - (fx / fpx)
        error = abs(xr_new - xr)
        
        steps.append({
            "iter": i, "root": xr_new, "f_root": f(xr_new), "error": error
        })
        
        if error < tol:
            return xr_new, "Converged", steps
            
        xr = xr_new

    return xr, "Max iterations reached", steps

def secant_method(func, x0, x1, tol, max_iter):
    steps = []
    for i in range(1, max_iter + 1):
        fx0 = func(x0)
        fx1 = func(x1)
        
        if (fx1 - fx0) == 0:
            return None, "Division by zero.", steps
            
        x2 = x1 - (fx1 * (x1 - x0)) / (fx1 - fx0)
        error = abs(x2 - x1)
        
        steps.append({
            "iter": i, "root": x2, "f_root": func(x2), "error": error
        })
        
        if error < tol:
            return x2, "Converged", steps
            
        x0 = x1
        x1 = x2
        
    return x2, "Max iterations reached", steps

def fixed_point_iteration(func_g_str, x0, tol, max_iter):
    # Input must be g(x) where x = g(x)
    g, _, _ = get_function(func_g_str)
    steps = []
    
    xr = x0
    for i in range(1, max_iter + 1):
        xr_new = g(xr)
        error = abs(xr_new - xr)
        
        steps.append({
            "iter": i, "root": xr_new, "g_root": xr_new, "error": error
        })
        
        if error < tol:
            return xr_new, "Converged", steps
            
        xr = xr_new
        
    return xr, "Max iterations reached", steps

def modified_secant(func, x0, tol, max_iter, delta=0.01):
    steps = []
    xr = x0
    for i in range(1, max_iter + 1):
        fx = func(xr)
        fx_delta = func(xr + delta * xr)
        
        denom = fx_delta - fx
        if denom == 0:
            return None, "Division by zero", steps
            
        xr_new = xr - (delta * xr * fx) / denom
        error = abs(xr_new - xr)
        
        steps.append({
            "iter": i, "root": xr_new, "f_root": func(xr_new), "error": error
        })
        
        if error < tol:
            return xr_new, "Converged", steps
            
        xr = xr_new

    return xr, "Max iterations reached", steps

# ==========================================
# CLI MAIN LOOP
# ==========================================
def run_cli():
    print("="*50)
    print("Zero of Functions (ZOF) Solver - CLI")
    print("="*50)
    
    while True:
        print("\nSelect Method:")
        print("1. Bisection Method")
        print("2. Regula Falsi Method")
        print("3. Secant Method")
        print("4. Newton-Raphson Method")
        print("5. Fixed Point Iteration")
        print("6. Modified Secant Method")
        print("Q. Quit")
        
        choice = input("Enter choice: ").strip().lower()
        if choice == 'q':
            break
            
        try:
            expr_str = input("Enter function (e.g., x**3 - x - 1): ")
            if choice != '5':
                f, _, _ = get_function(expr_str)
            
            tol = float(input("Enter tolerance (e.g., 0.0001): "))
            max_iter = int(input("Enter max iterations (e.g., 50): "))
            
            result, status, steps = None, "", []
            
            if choice == '1':
                a = float(input("Enter guess a: "))
                b = float(input("Enter guess b: "))
                result, status, steps = bisection_method(f, a, b, tol, max_iter)
                
            elif choice == '2':
                a = float(input("Enter guess a: "))
                b = float(input("Enter guess b: "))
                result, status, steps = regula_falsi(f, a, b, tol, max_iter)
                
            elif choice == '3':
                x0 = float(input("Enter guess x0: "))
                x1 = float(input("Enter guess x1: "))
                result, status, steps = secant_method(f, x0, x1, tol, max_iter)
                
            elif choice == '4':
                x0 = float(input("Enter initial guess x0: "))
                result, status, steps = newton_raphson(expr_str, x0, tol, max_iter)
                
            elif choice == '5':
                print("Note: For Fixed Point, enter g(x) where x = g(x)")
                x0 = float(input("Enter initial guess x0: "))
                result, status, steps = fixed_point_iteration(expr_str, x0, tol, max_iter)
                
            elif choice == '6':
                x0 = float(input("Enter initial guess x0: "))
                delta = float(input("Enter perturbation delta (e.g., 0.01): "))
                result, status, steps = modified_secant(f, x0, tol, max_iter, delta)
            
            # Output Results
            print(f"\nStatus: {status}")
            if result is not None:
                print(f"Estimated Root: {result:.6f}")
            
            print(f"\n{'Iter':<5} {'Root':<15} {'Error':<15}")
            print("-" * 40)
            for s in steps:
                print(f"{s['iter']:<5} {s['root']:<15.6f} {s['error']:<15.6f}")
                
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    run_cli()