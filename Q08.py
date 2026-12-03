"""Assignment 4 - Question 8: Calculate the GCD and LCM of two numbers using mathematical functions."""

import math

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

gcd_val = math.gcd(a, b)
lcm_val = math.lcm(a, b)

print(f"GCD of {a} and {b}: {gcd_val}")
print(f"LCM of {a} and {b}: {lcm_val}")
