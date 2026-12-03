"""Assignment 4 - Question 20: Write a function to reverse a given string."""


def reverse_string(text):
    """Return the reversed version of text."""
    return text[::-1]


user_text = input("Enter a string: ")
print("Reversed string:", reverse_string(user_text))
