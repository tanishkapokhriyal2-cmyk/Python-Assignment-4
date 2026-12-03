"""Assignment 4 - Question 43: Import the math module and calculate the square root and factorial of a number."""

import math

num = int(input("Enter a non-negative integer: "))

if num < 0:
    print("Please enter a non-negative integer.")
else:
    print(f"Square root of {num}: {math.sqrt(num):.4f}")
    print(f"Factorial of {num}: {math.factorial(num)}")
