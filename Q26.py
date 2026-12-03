"""Assignment 4 - Question 26: Function that accepts two arguments and returns their product."""


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
print("Product:", multiply(x, y))
