"""Assignment 4 - Question 15: Write a function to check whether a number is even or odd."""


def check_even_odd(number):
    """Return 'Even' if number is even, otherwise 'Odd'."""
    if number % 2 == 0:
        return "Even"
    return "Odd"


num = int(input("Enter an integer: "))
print(f"{num} is {check_even_odd(num)}.")
