"""Assignment 4 - Question 22: Write a function to find the largest element in a list."""


def find_largest(numbers):
    """Return the largest element in a list, or None if the list is empty."""
    if not numbers:
        return None
    largest = numbers[0]
    for item in numbers[1:]:
        if item > largest:
            largest = item
    return largest


sample_list = [18, 45, 7, 93, 62, 34]
print("List:", sample_list)
print("Largest element:", find_largest(sample_list))
