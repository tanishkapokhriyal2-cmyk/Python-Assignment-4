"""Assignment 4 - Question 24: Write a function to count vowels in a given string."""


def count_vowels(text):
    """Count and return the number of vowels in text."""
    vowels = "aeiouAEIOU"
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count


user_text = input("Enter a string: ")
print("Number of vowels:", count_vowels(user_text))
