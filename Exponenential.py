import math


def f(x):
    return math.exp(x) - 5 * x


a = float(input("Enter a: "))
b = float(input("Enter b: "))
tol = 0.001

if f(a) * f(b) >= 0:
    print("Invalid interval")
else:
    while abs(b - a) > tol:
        c = (a + b) / 2
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

    print("Root =", round((a + b) / 2, 4))