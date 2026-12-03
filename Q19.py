"""Assignment 4 - Question 19: Write a function to check whether a string is a palindrome."""


def is_palindrome(text):
    """Return True if the cleaned string reads the same forwards and backwards."""
    cleaned = text.strip().lower()
    return bool(cleaned) and cleaned == cleaned[::-1]


user_text = input("Enter a string: ")
if is_palindrome(user_text):
    print(f"'{user_text}' is a Palindrome.")
else:
    print(f"'{user_text}' is NOT a Palindrome.")
