from flask import Flask, render_template, request
import ZOF_CLI as solver

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    steps = []
    status = ""
    error_msg = ""
    
    # Capture form data to repopulate fields
    current_func = request.form.get('function', 'x**3 - x - 1')
    current_method = request.form.get('method', 'bisection')
    
    if request.method == 'POST':
        try:
            method = request.form.get('method')
            func_str = request.form.get('function')
            tol = float(request.form.get('tolerance'))
            max_iter = int(request.form.get('max_iter'))
            
            # Common inputs
            a = request.form.get('param_a')
            b = request.form.get('param_b')
            x0 = request.form.get('param_x0')
            x1 = request.form.get('param_x1')
            delta = request.form.get('param_delta')

            # Parse function
            f = None
            if method not in ['newton', 'fixed_point']:
                 f, _, _ = solver.get_function(func_str)
                 if f is None:
                     raise ValueError("Invalid Function Syntax")

            # Logic Dispatch
            if method == 'bisection':
                result, status, steps = solver.bisection_method(f, float(a), float(b), tol, max_iter)
            elif method == 'regula_falsi':
                result, status, steps = solver.regula_falsi(f, float(a), float(b), tol, max_iter)
            elif method == 'secant':
                result, status, steps = solver.secant_method(f, float(x0), float(x1), tol, max_iter)
            elif method == 'newton':
                result, status, steps = solver.newton_raphson(func_str, float(x0), tol, max_iter)
            elif method == 'fixed_point':
                result, status, steps = solver.fixed_point_iteration(func_str, float(x0), tol, max_iter)
            elif method == 'modified_secant':
                d_val = float(delta) if delta else 0.01
                result, status, steps = solver.modified_secant(f, float(x0), tol, max_iter, d_val)

        except Exception as e:
            error_msg = str(e)

    return render_template('index.html', 
                           result=result, 
                           steps=steps, 
                           status=status, 
                           error=error_msg,
                           request=request,
                           current_func=current_func,
                           current_method=current_method)

if __name__ == '__main__':
    app.run(debug=True)