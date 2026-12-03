"""Assignment 4 - Question 34: Function that accepts a string and returns the number of uppercase and lowercase characters."""


def count_case(text):
    """Return (uppercase_count, lowercase_count) for the given string."""
    upper = 0
    lower = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
    return upper, lower


user_str = input("Enter a string: ")
upper_cnt, lower_cnt = count_case(user_str)
print(f"Uppercase count: {upper_cnt}")
print(f"Lowercase count: {lower_cnt}")
