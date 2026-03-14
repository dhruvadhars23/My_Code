# Newton Raphson Method using SymPy

import sympy as sp

# Define symbol
x = sp.symbols('x')

# Input function
f_expr = input("Enter function f(x): ")

# Convert to sympy expression
f = sp.sympify(f_expr)

# Derivative
df = sp.diff(f, x)

# Function evaluator
def func(val):
    return float(f.subs(x, val))

def dfunc(val):
    return float(df.subs(x, val))

# Input interval and tolerance
a = float(input("Enter interval start a: "))
b = float(input("Enter interval end b: "))
tol = float(input("Enter tolerance: "))

# Check if root exists in interval
if func(a) * func(b) > 0:
    print("No root in this interval")
    exit()

# Initial guess (midpoint)
x0 = (a + b) / 2

print("\nInitial interval: [", a, ",", b, "]")
print("Initial guess x0 =", round(x0,6))

i = 1

while True:
    f0 = func(x0)
    df0 = dfunc(x0)

    x1 = x0 - f0/df0

    print("Iteration", i, "x =", round(x1,6))

    if abs(x1 - x0) < tol:
        break

    x0 = x1
    i += 1

print("\nRoot =", round(x1,6))