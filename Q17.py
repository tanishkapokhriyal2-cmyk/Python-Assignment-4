"""Assignment 4 - Question 17: Write a function to calculate the factorial of a number."""


def factorial(n):
    """Calculate factorial of a non-negative integer."""
    if n < 0:
        return None
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


num = int(input("Enter a non-negative integer: "))
ans = factorial(num)
if ans is None:
    print("Factorial is not defined for negative numbers.")
else:
    print(f"Factorial of {num} is {ans}")
