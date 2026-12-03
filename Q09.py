"""Assignment 4 - Question 9: Calculate the value of sine, cosine and tangent for a given angle."""

import math

angle_deg = float(input("Enter angle in degrees: "))
angle_rad = math.radians(angle_deg)

sin_val = math.sin(angle_rad)
cos_val = math.cos(angle_rad)

print(f"sin({angle_deg} deg) = {sin_val:.4f}")
print(f"cos({angle_deg} deg) = {cos_val:.4f}")
if abs(cos_val) < 1e-12:
    print(f"tan({angle_deg} deg) is undefined.")
else:
    print(f"tan({angle_deg} deg) = {math.tan(angle_rad):.4f}")
