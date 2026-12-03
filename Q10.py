"""Assignment 4 - Question 10: Demonstrate the use of ceil(), floor() and sqrt() functions."""

import math

value = float(input("Enter a positive decimal number: "))

print(f"math.ceil({value})  = {math.ceil(value)}")
print(f"math.floor({value}) = {math.floor(value)}")
if value >= 0:
    print(f"math.sqrt({value})  = {math.sqrt(value):.4f}")
else:
    print("math.sqrt() requires a non-negative number.")
