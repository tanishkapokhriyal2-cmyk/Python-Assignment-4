"""Assignment 4 - Question 18: Write a function to check whether a number is prime."""


def is_prime(n):
    """Return True if n is a prime number, False otherwise."""
    if n <= 1:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True


num = int(input("Enter an integer: "))
if is_prime(num):
    print(f"{num} is a Prime number.")
else:
    print(f"{num} is NOT a prime number.")
