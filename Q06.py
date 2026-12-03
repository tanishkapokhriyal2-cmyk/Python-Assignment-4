"""Assignment 4 - Question 6: Calculate the square root of a number using the math module."""

import math

number = float(input("Enter a non-negative number: "))

if number < 0:
    print("Square root is not defined for negative real numbers.")
else:
    result = math.sqrt(number)
    print(f"Square root of {number} is {result:.4f}")
