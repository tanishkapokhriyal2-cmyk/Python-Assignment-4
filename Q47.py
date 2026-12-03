"""Assignment 4 - Question 47: Use the random module to generate five random integers."""

import random

print("Five random integers between 1 and 100:")
for i in range(1, 6):
    rand_num = random.randint(1, 100)
    print(f"Random integer {i}: {rand_num}")
