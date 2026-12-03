"""Assignment 4 - Question 41: Import a user-defined module to calculate the square of a number."""

import square_module

num = float(input("Enter a number: "))
result = square_module.square(num)
print(f"Square of {num} using square_module: {result}")
