"""Assignment 4 - Question 35: Function that returns both the sum and product of two numbers."""


def sum_and_product(a, b):
    """Return a tuple of (sum, product) of two numbers."""
    return a + b, a * b


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
total, product = sum_and_product(num1, num2)
print(f"Sum: {total}")
print(f"Product: {product}")
