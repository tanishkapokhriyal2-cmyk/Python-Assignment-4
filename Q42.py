"""Assignment 4 - Question 42: Create and use a module for addition, subtraction, multiplication and division."""

import calculator_module

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", calculator_module.add(a, b))
print("Subtraction:", calculator_module.subtract(a, b))
print("Multiplication:", calculator_module.multiply(a, b))

quotient = calculator_module.divide(a, b)
if quotient is None:
    print("Division: Cannot divide by zero.")
else:
    print("Division:", quotient)
