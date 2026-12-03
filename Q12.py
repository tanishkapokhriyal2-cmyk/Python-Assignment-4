"""Assignment 4 - Question 12: Write a function to add two numbers and display their sum."""


def add_numbers(a, b):
    """Display the sum of two numbers."""
    total = a + b
    print(f"Sum of {a} and {b} is {total}")


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
add_numbers(num1, num2)
