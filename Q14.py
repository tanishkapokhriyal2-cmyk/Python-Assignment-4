"""Assignment 4 - Question 14: Write a function to find the square and cube of a given number."""


def square_and_cube(number):
    """Return a tuple containing (square, cube) of a number."""
    return number ** 2, number ** 3


val = float(input("Enter a number: "))
sq, cb = square_and_cube(val)
print(f"Square of {val}: {sq}")
print(f"Cube of {val}: {cb}")
