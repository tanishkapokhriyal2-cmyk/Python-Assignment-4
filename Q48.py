"""Assignment 4 - Question 48: Use the math module to calculate the value of a mathematical expression."""

import math

x = float(input("Enter value for x: "))
y = float(input("Enter value for y: "))

# Expression: sqrt(x^2 + y^2) + sin(pi / 4) * log10(100)
result = math.sqrt(math.pow(x, 2) + math.pow(y, 2)) + math.sin(math.pi / 4) * math.log10(100)
print(f"Value of expression sqrt(x^2 + y^2) + sin(pi/4)*log10(100) = {result:.4f}")
