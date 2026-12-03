"""Assignment 4 - Question 46: Demonstrate importing a module using an alias."""

import math as m

angle = 45
print(f"Value of pi via alias 'm': {m.pi:.5f}")
print(f"cos({angle} deg) via alias 'm': {m.cos(m.radians(angle)):.4f}")
