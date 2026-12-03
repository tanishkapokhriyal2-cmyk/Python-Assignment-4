"""Assignment 4 - Question 45: Demonstrate the use of the 'from module import *' statement."""

from math import *  # noqa: F403

radius = 5.0
area = pi * pow(radius, 2)  # noqa: F405
print(f"Circle area (radius={radius}) using 'from math import *': {area:.2f}")
print(f"sqrt(81) = {sqrt(81)}")  # noqa: F405
