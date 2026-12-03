"""Assignment 4 - Question 44: Demonstrate importing a specific function from a module."""

from math import sqrt

number = float(input("Enter a non-negative number: "))

if number < 0:
    print("Square root requires a non-negative number.")
else:
    print(f"Square root of {number} using 'from math import sqrt': {sqrt(number):.4f}")
