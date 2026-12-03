"""User-defined arithmetic module for Assignment 4 Question 42."""


def add(a, b):
    """Return sum of a and b."""
    return a + b


def subtract(a, b):
    """Return difference a - b."""
    return a - b


def multiply(a, b):
    """Return product of a and b."""
    return a * b


def divide(a, b):
    """Return quotient a / b, or None if b is zero."""
    if b == 0:
        return None
    return a / b
