"""Assignment 4 - Question 32: Function to demonstrate variable-length arguments using *args."""


def calculate_total(*args):
    """Sum any number of positional arguments passed via *args."""
    return sum(args)


print("Sum of (10, 20):", calculate_total(10, 20))
print("Sum of (1, 2, 3, 4, 5):", calculate_total(1, 2, 3, 4, 5))
print("Sum of ():", calculate_total())
