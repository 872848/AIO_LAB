import math

def rosenbrock(x, y, a=1, b=100):
    return (a - x)**2 + b*(y - x*x)**2

def golden_section_search(f, a, b, tol=1e-5, max_iter=100):
    gr = (math.sqrt(5) - 1) / 2
    c = b - gr*(b-a)
    d = a + gr*(b-a)
    fc = f(c)
    fd = f(d)
    it = 0
    while abs(b - a) > tol and it < max_iter:
        if fc < fd:
            b = d
            d = c
            fd = fc
            c = b - gr*(b-a)
            fc = f(c)
        else:
            a = c
            c = d
            fc = fd
            d = a + gr*(b-a)
            fd = f(d)
        it += 1
    x_opt = (a+b)/2
    return {'x': x_opt, 'f': f(x_opt), 'iters': it}

# A tiny steepest descent for Rosenbrock (very basic; for demo only)
def gradient_rosenbrock(x, y, a=1, b=100):
    # partial derivatives
    dx = -2*(a - x) - 4*b*x*(y - x*x)
    dy = 2*b*(y - x*x)
    return dx, dy

def steepest_descent(x0, y0, lr=1e-3, max_iter=10000, tol=1e-6):
    x, y = x0, y0
    for i in range(max_iter):
        gx, gy = gradient_rosenbrock(x, y)
        x_new = x - lr*gx
        y_new = y - lr*gy
        if math.hypot(x_new - x, y_new - y) < tol:
            return {'x': (x_new, y_new), 'iters': i+1}
        x, y = x_new, y_new
    return {'x': (x, y), 'iters': max_iter}
