#Secant method 
import math
f = input ("Enter funtion f(x): ")

def func(x):
    return eval(f)

x0 = float(input("Enter x0: "))
x1 = float(input("Enter x1: "))
tol = float(input("Enter tolerance: "))

print("\nIter\t x0\t\t x1\t\t x1\t\t x2\t\t f(x2)")

i = 1
while True:
    x2 = x1 - (func(x1)*(x1-x0))/(func(x1)-func(x0))

    print(i, "\t", round(x0,6), "\t", round(x1,6), "\t", round(x2,6), "\t", round(func(x2),6))

    if abs(x2 - x1) < tol:
        break

    x0 = x1
    x1 = x2
    i += 1

print("\nApproximate Root = ", round(x2,6))