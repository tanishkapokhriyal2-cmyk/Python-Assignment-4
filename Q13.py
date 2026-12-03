"""Assignment 4 - Question 13: Write a function to calculate the area of a circle."""

import math


def circle_area(radius):
    """Return the area of a circle for a non-negative radius."""
    return math.pi * (radius ** 2)


r = float(input("Enter radius of the circle: "))
if r < 0:
    print("Radius cannot be negative.")
else:
    print(f"Area of the circle: {circle_area(r):.2f}")
