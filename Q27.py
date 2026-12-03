"""Assignment 4 - Question 27: Function that accepts three numbers and returns the greatest number."""


def max_of_three(a, b, c):
    """Return the greatest of three numbers."""
    return max(a, b, c)


n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))
n3 = float(input("Enter third number: "))
print("Greatest number:", max_of_three(n1, n2, n3))
