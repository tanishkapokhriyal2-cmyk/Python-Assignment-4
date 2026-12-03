"""Assignment 4 - Question 21: Write a function to calculate the sum of digits of a number."""


def sum_of_digits(number):
    """Return the sum of digits of an integer."""
    temp = abs(number)
    total = 0
    while temp > 0:
        total += temp % 10
        temp //= 10
    return total


num = int(input("Enter an integer: "))
print(f"Sum of digits of {num}: {sum_of_digits(num)}")
