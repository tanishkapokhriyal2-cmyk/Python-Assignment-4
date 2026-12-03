"""Assignment 4 - Question 25: Write a function to find the length of a string without using the len() function."""


def custom_length(text):
    """Calculate the length of a string by iterating over its characters."""
    count = 0
    for _ in text:
        count += 1
    return count


user_text = input("Enter a string: ")
print("Length of the string:", custom_length(user_text))
