"""Assignment 4 - Question 7: Calculate the factorial of a number using the math module."""

import math

number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Factorial is not defined for negative integers.")
else:
    print(f"Factorial of {number} is {math.factorial(number)}")
